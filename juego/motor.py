"""Reglas del juego (sección 15 de docs/propuesta_historia.md). No sabe nada de pantallas ni de teclados."""

import datetime
import re
import unicodedata

from juego.historia import ErrorHistoria, cumple
from juego.partida import KARMA_BAJO, Decision, FinDeCapitulo, Partida
from juego.reportes import BLOQUES, CAPITULOS_JUGABLES, informe_capitulo, informe_completo, recorrido

CONTRASENA = "callate y baila"
MESES = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre")


def normalizar(texto):
    """Quita acentos, mayúsculas y puntuación para comparar lo que escribe el jugador."""
    sin_acentos = unicodedata.normalize("NFD", texto)
    sin_acentos = "".join(letra for letra in sin_acentos if unicodedata.category(letra) != "Mn")
    return " ".join(re.findall(r"\w+", sin_acentos.casefold()))


class Motor:
    """Lleva la partida: muestra cada nodo, pide la decisión y aplica lo que provoca."""

    def __init__(self, historia, interfaz, progreso, con_tiempo=True, hoy=None):
        self.historia = historia
        self.interfaz = interfaz
        self.progreso = progreso
        self.con_tiempo = con_tiempo
        self.hoy = hoy or datetime.date.today()
        self.segunda_partida = progreso.partidas_terminadas > 0
        self.partida = Partida(nodo=historia.inicio, karma=historia.karma_inicial)
        # Si ya se terminó el juego antes, la historia cambia algunas cosas (pistas, SMS de Kenny).
        if self.segunda_partida:
            self.partida.marcas.add("segunda_partida")

    # ----------------------------------------------------------------------- ciclo principal

    def jugar(self):
        """Recorre la historia hasta un final del juego y devuelve su título."""
        while True:
            nodo = self.historia.nodo(self.partida.nodo)
            siguiente = self._procesar(nodo)
            if siguiente is None:
                return nodo["fin"]
            self.partida.nodo = siguiente

    def _procesar(self, nodo):
        partida = self.partida
        # Foto del estado por si luego hay que reintentar desde aquí.
        if nodo["opciones"]:
            partida.guardar_foto(nodo["id"])
        partida.marcas.update(nodo["marcas"])
        self._actualizar_marcas_del_motor()
        self.progreso.nodos.add(nodo["id"])

        self.interfaz.escena(nodo, partida)
        self._mostrar_nodo(nodo)
        if nodo["entrada"]:
            self._pedir_entrada(nodo["entrada"])

        # Fallo: se pierde al sujeto y se vuelve al último punto de control.
        if nodo["fallo"]:
            partida.registrar_perdido(nodo["costo"])
            if nodo["liberacion"]:
                partida.marcas.add("vio_liberacion")
            self.interfaz.alerta("SUJETO PERDIDO. Asignando uno nuevo…")
            if not nodo["opciones"]:
                self.interfaz.continuar()
                partida.restaurar_foto(nodo["fallo"])
                return nodo["fallo"]

        if nodo["fin"]:
            return self._cerrar(nodo)

        # Solo salen las opciones cuya condición se cumple (marcas y karma de decisiones anteriores).
        disponibles = [opcion for opcion in nodo["opciones"] if self._se_cumple(opcion["condicion"])]
        if disponibles:
            return self._decidir(nodo, disponibles)

        # Nodo sin opciones: se brinca al primer destino que cumpla su condición.
        for salto in nodo["ir"]:
            if self._se_cumple(salto["condicion"]):
                if nodo["texto"] and not nodo["entrada"]:
                    self.interfaz.continuar()
                return salto["destino"]
        raise ErrorHistoria(f"El nodo {nodo['id']} no tiene ninguna salida disponible.")

    def _se_cumple(self, condicion):
        return cumple(condicion, self.partida.marcas, self.partida.karma)

    def _actualizar_marcas_del_motor(self):
        partida = self.partida
        marcas = partida.marcas
        if partida.perdidos:
            marcas.discard("sin_fallos")
        else:
            marcas.add("sin_fallos")
        jugo_todo = all(f"fin_{capitulo}" in marcas for capitulo in CAPITULOS_JUGABLES)
        de_capitulos = [d for d in partida.decisiones if d.capitulo in CAPITULOS_JUGABLES]
        if jugo_todo and not partida.perdidos and all(d.canon for d in de_capitulos):
            marcas.add("todo_canon")
        else:
            marcas.discard("todo_canon")

    # ----------------------------------------------------------------------- mostrar

    def _mostrar_nodo(self, nodo):
        encabezado = self._encabezado(nodo)
        parrafos = []
        for linea in nodo["texto"]:
            if not self._se_cumple(linea["si"]):
                continue
            if linea["texto"].strip() == "{bloque}":
                parrafos.append(self._bloque(nodo))
            else:
                parrafos.append(self._sustituir(linea["texto"]))
        if nodo["mostrar"] and not any(linea["texto"].strip() == "{bloque}" for linea in nodo["texto"]):
            parrafos.append(self._bloque(nodo))
        if parrafos:
            self.interfaz.encabezado(encabezado)
            self.interfaz.parrafos(parrafos)

    def _encabezado(self, nodo):
        capitulo = self.historia.capitulo_de(nodo)
        # La primera exhibición termina pasada la medianoche: desde ahí, el museo también es mañana.
        manana = capitulo["meta"].get("dia") == "mañana" or bool(self.partida.fines)
        fecha = self.hoy + datetime.timedelta(days=1 if manana else 0)
        partes = [nodo["hora"], nodo["lugar"], f"{fecha.day} de {MESES[fecha.month - 1]}"]
        return " · ".join(parte for parte in partes if parte)

    def _bloque(self, nodo):
        generador = BLOQUES.get(nodo["mostrar"])
        if generador is None:
            raise ErrorHistoria(f"Bloque desconocido en {nodo['id']}: {nodo['mostrar']}")
        return "\n".join(generador(self.partida))

    def _sustituir(self, texto):
        return texto.replace("{nombre}", self.partida.nombre).replace("{invitado}", self.partida.invitado)

    # ----------------------------------------------------------------------- entradas de texto

    def _pedir_entrada(self, tipo):
        match tipo:
            case "nombre":
                self.partida.nombre = self._pedir_no_vacio("Tu nombre")
            case "invitado":
                self.partida.invitado = self._pedir_no_vacio("Su nombre")
            case "contrasena":
                self._pedir_contrasena()
            case _:
                raise ErrorHistoria(f"Entrada desconocida: {tipo}")

    def _pedir_no_vacio(self, indicacion):
        # No deja avanzar con el nombre vacío.
        while True:
            texto = self.interfaz.pedir_texto(indicacion).strip()
            if texto:
                return texto

    def _pedir_contrasena(self):
        intentos = 0
        while normalizar(self.interfaz.pedir_texto("Las tres palabras")) != CONTRASENA:
            intentos += 1
            # A los tres intentos fallidos se le da una pista con las tres palabras.
            mensaje = "Las casillas se apagan."
            if intentos >= 3:
                palabras = (self.historia.capitulos[c]["meta"]["palabra"] for c in CAPITULOS_JUGABLES)
                mensaje += " Una voz, muy cerca: «Mensaje enviado: " + " · ".join(palabras) + "»."
            self.interfaz.parrafos([mensaje])

    # ----------------------------------------------------------------------- decidir

    def _decidir(self, nodo, disponibles):
        limite = self._limite_de_tiempo(nodo, disponibles)
        inicio = self.interfaz.reloj()
        indice = self.interfaz.elegir([opcion["texto"] for opcion in disponibles], limite)
        segundos = self.interfaz.reloj() - inicio
        por_tiempo = indice is None
        # Si se acabó el tiempo, cuenta como si hubiera elegido quedarse callado.
        if por_tiempo:
            opcion = next(opcion for opcion in disponibles if opcion["silencio"])
        else:
            opcion = disponibles[indice]
        self._aplicar(nodo, opcion, segundos, por_tiempo)
        return opcion["destino"]

    def _limite_de_tiempo(self, nodo, disponibles):
        """Sin una opción de silencio disponible no hay qué aplicar al acabarse el tiempo, y no se cuenta."""
        if self.con_tiempo and nodo["tiempo"] and any(opcion["silencio"] for opcion in disponibles):
            return nodo["tiempo"]
        return None

    def _aplicar(self, nodo, opcion, segundos, por_tiempo):
        partida = self.partida
        capitulo = self.historia.capitulo_de(nodo)
        # Aquí es donde la decisión deja huella: karma, marcas y el registro para los informes.
        if opcion["reintento"]:
            partida.restaurar_foto(opcion["destino"])
            if nodo["liberacion"]:
                partida.marcas.add("vio_liberacion")
        else:
            partida.sumar_karma(opcion["karma"])
            partida.marcas.update(opcion["marcas"])
        partida.decisiones.append(Decision(
            capitulo=capitulo["id"],
            nodo=nodo["id"],
            hora=nodo["hora"],
            sujeto=capitulo["meta"]["sujeto"],
            texto=opcion["texto"],
            orden=opcion["orden"],
            peso=opcion["peso"],
            consecuencia=opcion["consecuencia"],
            canon=opcion["canon"],
            segundos=segundos,
            por_tiempo=por_tiempo,
        ))
        if por_tiempo:
            self.interfaz.parrafos(["Se acabó el tiempo. El silencio también es una orden."])
        if self.segunda_partida and capitulo["meta"].get("eco") == "segunda_partida" and opcion["orden"]:
            if opcion["orden"] != "…":
                self.interfaz.sms(opcion["orden"].lower())

    # ----------------------------------------------------------------------- finales

    def _cerrar(self, nodo):
        self.progreso.finales.add(nodo["fin"])
        # "final" = final del juego completo; si no, solo termina el capítulo y se regresa al museo.
        if nodo["final"]:
            self.progreso.partidas_terminadas += 1
            self.progreso.guardar()
            self.interfaz.alerta(f"FIN: {nodo['fin']}")
            self.interfaz.continuar()
            if self.interfaz.pregunta("¿Quieres ver tu recorrido completo?"):
                self.interfaz.parrafos(["\n".join(recorrido(self.historia, self.partida))])
            return None
        self._cerrar_capitulo(nodo)
        return self.historia.regreso_museo

    def _cerrar_capitulo(self, nodo):
        partida = self.partida
        capitulo = nodo["capitulo"]
        partida.fines.append(FinDeCapitulo(capitulo, nodo["fin"], nodo["titular"], nodo["hora"]))
        partida.marcas.add(f"fin_{capitulo}")
        if partida.karma <= KARMA_BAJO:
            partida.marcas.add(f"bajo_{capitulo}")
        self.progreso.guardar()

        self.interfaz.continuar()
        self.interfaz.separador()
        informe = informe_capitulo(self.historia, partida, capitulo, nodo["fin"], self.progreso)
        self.interfaz.parrafos(["\n".join(informe)])
        if self.interfaz.pregunta("¿Quieres ver todas tus decisiones?"):
            self.interfaz.parrafos(["\n".join(informe_completo(partida, capitulo))])
        palabra = self.historia.capitulos[capitulo]["meta"].get("palabra")
        if palabra:
            self.interfaz.alerta(f"Mensaje enviado: {palabra}")
        self.interfaz.continuar()
