"""Pruebas del motor sobre la historia real. Se ejecutan con: python -m unittest"""

import datetime
import io
import random
import tempfile
import unittest
from pathlib import Path

from juego.historia import Historia, cumple
from juego.interfaz import Interfaz
from juego.motor import Motor, normalizar
from juego.progreso import Progreso
from juego.reportes import bloque_camara, bloque_noticias, bloque_perdidos, informe_capitulo
from juego.terminal import InterfazTerminal

HISTORIA = Historia.cargar()
LOS_DOS = {"fin_rescate", "fin_llamada", "bajo_rescate", "bajo_llamada"}


class InterfazDePrueba(Interfaz):
    """Decide con una función y guarda todo lo que el motor muestra."""

    def __init__(self, decidir, contrasena="Cállate y BAILA"):
        self.decidir = decidir
        self.contrasena = contrasena
        self.motor = None
        self.textos = []
        self.alertas = []
        self.mensajes = []
        self.limites = []

    def encabezado(self, texto):
        self.textos.append(texto)

    def parrafos(self, parrafos):
        self.textos += parrafos

    def alerta(self, texto):
        self.alertas.append(texto)

    def sms(self, texto):
        self.mensajes.append(texto)

    def separador(self):
        pass

    def continuar(self):
        pass

    def pregunta(self, texto):
        return True

    def pedir_texto(self, indicacion):
        return self.contrasena if indicacion == "Las tres palabras" else "Ana"

    def elegir(self, opciones, segundos):
        self.limites.append(segundos)
        return self.decidir(self.motor, opciones)


def canon(motor, opciones):
    """Sigue la línea original; donde no la hay, toma la primera opción."""
    nodo = HISTORIA.nodo(motor.partida.nodo)
    visibles = [o for o in nodo["opciones"] if o["texto"] in opciones and cumple(o["condicion"], motor.partida.marcas, motor.partida.karma)]
    return next((i for i, o in enumerate(visibles) if o["canon"]), 0)


class ConProgreso(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "progreso.json"

    def motor(self, decidir, desde=None, marcas=(), karma=None, **opciones):
        interfaz = InterfazDePrueba(decidir)
        motor = Motor(HISTORIA, interfaz, Progreso(self.ruta), hoy=datetime.date(2026, 11, 8), **opciones)
        interfaz.motor = motor
        if desde:
            motor.partida.nodo = desde
        motor.partida.marcas.update(marcas)
        if karma is not None:
            motor.partida.karma = karma
        return motor, interfaz

    def avanzar_hasta(self, motor, final):
        """Avanza nodo por nodo hasta que aparece un final cuyo título es el indicado o un final del juego."""
        for _ in range(2000):
            nodo = HISTORIA.nodo(motor.partida.nodo)
            siguiente = motor._procesar(nodo)
            if nodo["fin"]:
                self.assertEqual(nodo["fin"], final)
                return nodo
            motor.partida.nodo = siguiente
        self.fail("La partida no termina.")


class Condiciones(unittest.TestCase):
    def test_condiciones(self):
        self.assertTrue(cumple([], set(), 2.5))
        self.assertTrue(cumple(["a", "!b", "k>=2.5", "k<3"], {"a"}, 2.5))
        self.assertFalse(cumple(["!a"], {"a"}, 2.5))
        self.assertFalse(cumple(["k<=1.4"], set(), 1.5))

    def test_contrasena_sin_acentos_ni_mayusculas(self):
        self.assertEqual(normalizar("  CÁLLATE · Y · baila!! "), "callate y baila")


class LineaOriginal(ConProgreso):
    def test_llega_al_final_de_la_serie_en_cada_capitulo(self):
        for inicio, final in (("R000", "El himno nacional"), ("L000", "Smithereens"), ("N000", "Shut Up and Dance")):
            with self.subTest(final=final):
                motor, _ = self.motor(canon, desde=inicio, marcas={"fin_rescate", "fin_llamada"})
                self.avanzar_hasta(motor, final)


class PuertaDeKenny(ConProgreso):
    def opciones_del_vestibulo(self, marcas):
        motor, interfaz = self.motor(lambda m, o: 0, marcas=marcas)
        vistas = []
        interfaz.decidir = lambda m, opciones: (vistas.extend(opciones), 0)[1]
        motor._procesar(HISTORIA.nodo("M010"))
        return vistas

    def test_sin_senal_hasta_terminar_los_otros_dos(self):
        for marcas, abierta in ((set(), False), ({"fin_rescate"}, False), ({"fin_llamada"}, False), ({"fin_rescate", "fin_llamada"}, True)):
            with self.subTest(marcas=marcas):
                vistas = self.opciones_del_vestibulo(marcas)
                self.assertEqual(any("Número desconocido" in opcion for opcion in vistas), abierta)


class Climax(ConProgreso):
    def disparar(self, desde, marcas, karma):
        motor, _ = self.motor(lambda m, o: 0, desde=desde, marcas=marcas, karma=karma)
        motor.partida.nodo = motor._procesar(HISTORIA.nodo(desde))
        return motor.partida.nodo

    def test_con_karma_bajo_en_los_dos_la_bala_es_real(self):
        self.assertEqual(self.disparar("N029R", LOS_DOS, 1.0), "NE18")
        self.assertEqual(self.disparar("N029V", LOS_DOS, 1.0), "NE19")

    def test_sin_la_condicion_completa_hace_clic(self):
        self.assertEqual(self.disparar("N029R", {"bajo_rescate"}, 1.0), "N029")
        self.assertEqual(self.disparar("N029R", LOS_DOS, 3.0), "N029")
        self.assertEqual(self.disparar("N029V", {"bajo_llamada"}, 1.0), "N029")

    def test_confeti_siempre_acaba_en_ascenso(self):
        motor, _ = self.motor(canon, desde="F015", marcas={"confeti"}, karma=4.0)
        self.assertEqual(motor.jugar(), "Ascenso")


class Fallos(ConProgreso):
    def test_fallo_restaura_el_punto_de_control_y_guarda_el_costo(self):
        secuencia = iter([2])  # R002: reenviarle la foto a Cairns.
        motor, interfaz = self.motor(lambda m, o: next(secuencia), desde="R002", karma=3.0)
        motor.partida.nodo = motor._procesar(HISTORIA.nodo("R002"))
        motor.partida.karma = 1.0
        motor.partida.marcas.add("algo_que_no_estaba")
        destino = motor._procesar(HISTORIA.nodo("RF01"))
        self.assertEqual(destino, HISTORIA.nodo("RF01")["fallo"])
        self.assertIn("SUJETO PERDIDO. Asignando uno nuevo…", interfaz.alertas)
        self.assertEqual(len(motor.partida.perdidos), 1)
        self.assertTrue(motor.partida.decisiones[-1].revertida)

    def test_mismo_costo_no_se_cuenta_dos_veces(self):
        motor, _ = self.motor(lambda m, o: 0)
        motor.partida.registrar_perdido("Jane")
        motor.partida.registrar_perdido("Jane")
        self.assertEqual(bloque_perdidos(motor.partida)[0], "SUJETOS PERDIDOS BAJO SU TURNO: 1")

    def test_liberacion_reintentar_restaura_y_deja_vio_liberacion(self):
        motor, _ = self.motor(lambda m, o: o.index("Reintentar"), desde="LF01", karma=3.0)
        motor.partida.guardar_foto("L001")
        motor.partida.karma = 0.5
        destino = motor._procesar(HISTORIA.nodo("LF01"))
        self.assertEqual(destino, "L001")
        self.assertEqual(motor.partida.karma, 3.0)
        self.assertIn("vio_liberacion", motor.partida.marcas)

    def test_liberacion_dejarlo_asi_sigue_adelante(self):
        motor, _ = self.motor(lambda m, o: o.index("Dejarlo así"), desde="LF01")
        self.assertEqual(motor._procesar(HISTORIA.nodo("LF01")), "LX01")


class Tiempo(ConProgreso):
    def nodo_con_tiempo(self):
        return next(n for n in HISTORIA.nodos.values() if n["tiempo"] and not n["fallo"] and all(not o["condicion"] for o in n["opciones"]))

    def test_si_se_acaba_el_tiempo_se_aplica_el_silencio(self):
        nodo = self.nodo_con_tiempo()
        motor, interfaz = self.motor(lambda m, o: None, desde=nodo["id"])
        destino = motor._procesar(nodo)
        silencio = next(o for o in nodo["opciones"] if o["silencio"])
        self.assertEqual(destino, silencio["destino"])
        self.assertTrue(motor.partida.decisiones[-1].por_tiempo)
        self.assertEqual(interfaz.limites, [nodo["tiempo"]])

    def test_sin_tiempo_no_hay_cuenta_regresiva(self):
        nodo = self.nodo_con_tiempo()
        motor, interfaz = self.motor(lambda m, o: 0, desde=nodo["id"], con_tiempo=False)
        motor._procesar(nodo)
        self.assertEqual(interfaz.limites, [None])

    def test_sin_opcion_de_silencio_disponible_no_se_cuenta(self):
        motor, interfaz = self.motor(lambda m, o: 0, desde="V014", marcas={"dijo_no_tv"})
        motor._procesar(HISTORIA.nodo("V014"))
        self.assertEqual(interfaz.limites[-1], None)


class Informe(ConProgreso):
    def test_informe_de_la_linea_original(self):
        motor, interfaz = self.motor(canon, desde="R000")
        self.avanzar_hasta(motor, "El himno nacional")
        texto = "\n".join(interfaz.textos)
        self.assertIn("INFORME DEL SUJETO: Michael Callow", texto)
        self.assertIn("RESULTADO: El himno nacional", texto)
        self.assertIn("DECISIONES QUE CAMBIARON TODO", texto)
        self.assertIn("LO QUE TAMBIÉN TUVO UN PRECIO", texto)
        self.assertIn("CAMINOS NO TOMADOS: 14 de 15", texto)
        self.assertIn("HISTORIA DESCUBIERTA:", texto)
        self.assertIn("TODAS TUS DECISIONES", texto)
        self.assertIn("Mensaje enviado: CÁLLATE", interfaz.alertas)
        self.assertIn("fin_rescate", motor.partida.marcas)

    def test_karma_bajo_marca_el_capitulo(self):
        motor, _ = self.motor(canon, desde="RE01", karma=1.0)
        motor._procesar(HISTORIA.nodo("RE01"))
        self.assertIn("bajo_rescate", motor.partida.marcas)

    def test_todas_las_opciones_de_capitulo_tienen_consecuencia(self):
        faltantes = [
            nodo["id"] for capitulo in ("rescate", "llamada", "numero")
            for nodo in HISTORIA.capitulos[capitulo]["nodos"]
            for opcion in nodo["opciones"] if not opcion["consecuencia"]
        ]
        self.assertEqual(faltantes, [])

    def test_marek_dudek_no_acaba_herido_si_lo_sueltan(self):
        soltar = next(o for o in HISTORIA.nodo("S021B")["opciones"] if o["texto"].startswith("Soltarlo"))
        self.assertNotIn("inocente", soltar["marcas"] + HISTORIA.nodo("S021B")["marcas"])

    def test_la_pistola_que_nadie_cargo_esta_vacia(self):
        sin_tocar = next(o for o in HISTORIA.nodo("L001B")["opciones"] if o["silencio"])
        self.assertIn("pistola_vacia", sin_tocar["marcas"])


class Bloques(ConProgreso):
    def test_noticias_ordenadas_por_hora(self):
        motor, _ = self.motor(lambda m, o: 0)
        for nodo in ("RE01", "LE02"):
            motor.partida.karma = 3.0
            motor._cerrar_capitulo(HISTORIA.nodo(nodo))
        lineas = bloque_noticias(motor.partida)
        self.assertEqual(lineas, sorted(lineas))
        self.assertEqual(len(lineas), 2)

    def test_cada_noticia_lleva_solo_la_hora_de_su_titular(self):
        motor, _ = self.motor(lambda m, o: 0)
        motor._cerrar_capitulo(HISTORIA.nodo("RE01"))
        self.assertEqual(bloque_noticias(motor.partida), ["  " + HISTORIA.nodo("RE01")["titular"]])

    def test_camara_rapidas_y_lenta(self):
        motor, _ = self.motor(lambda m, o: 0, desde="R001")
        motor._procesar(HISTORIA.nodo("R001"))
        self.assertEqual(bloque_camara(motor.partida)[0], "TUS DECISIONES MÁS RÁPIDAS:")


class Encabezado(ConProgreso):
    def test_el_museo_pasa_al_dia_siguiente_al_salir_de_la_primera_exhibicion(self):
        motor, _ = self.motor(lambda m, o: 0)
        self.assertEqual(motor._encabezado(HISTORIA.nodo("M001")), "22:47 · Puerta del museo · 8 de noviembre")
        self.assertEqual(motor._encabezado(HISTORIA.nodo("R001")), "04:12 · Dormitorio, Downing Street · 9 de noviembre")
        motor._cerrar_capitulo(HISTORIA.nodo("RE01"))
        self.assertEqual(motor._encabezado(HISTORIA.nodo("M021")), "00:10 · Vestíbulo · 9 de noviembre")


class PartidasCompletas(ConProgreso):
    def test_al_azar_siempre_terminan_y_no_rompen_ninguna_regla(self):
        azar = random.Random(7)
        finales = set()
        for _ in range(300):
            motor, _interfaz = self.motor(lambda m, opciones: azar.randrange(len(opciones)))
            finales.add(motor.jugar())
            self.assertGreaterEqual(motor.partida.karma, 0)
            self.assertLessEqual(motor.partida.karma, 5)
        self.assertEqual(finales, {"Exposición", "Salida", "Ascenso"})

    def test_la_segunda_partida_activa_el_eco_de_kenny(self):
        motor, _ = self.motor(canon)
        motor.jugar()
        self.assertEqual(Progreso(self.ruta).partidas_terminadas, 1)
        motor, interfaz = self.motor(canon, desde="N000", marcas={"fin_rescate", "fin_llamada"})
        self.assertIn("segunda_partida", motor.partida.marcas)
        self.avanzar_hasta(motor, "Shut Up and Dance")
        self.assertTrue(interfaz.mensajes)
        self.assertTrue(all(m == m.lower() for m in interfaz.mensajes))

    def test_seguir_todo_el_guion_se_nota_en_la_sala_final(self):
        motor, interfaz = self.motor(canon)
        motor.jugar()
        self.assertIn("todo_canon", motor.partida.marcas)
        self.assertIn("sin_fallos", motor.partida.marcas)
        texto = "\n".join(interfaz.textos)
        self.assertIn("COINCIDENCIA CON EL GUION: 100 %", texto)
        self.assertIn("Tú no perdiste a nadie.", texto)

    def test_nombre_y_contrasena(self):
        motor, interfaz = self.motor(canon)
        motor.jugar()
        self.assertEqual(motor.partida.nombre, "Ana")
        self.assertFalse(any("{nombre}" in texto or "{invitado}" in texto or "{bloque}" in texto for texto in interfaz.textos))


class TecladoFalso:
    """Entrega teclas programadas: un número con Enter, o nada para que se acabe el tiempo."""

    def __init__(self, teclas):
        self.teclas = list(teclas)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def hay_tecla(self):
        return bool(self.teclas)

    def leer(self):
        return self.teclas.pop(0)


class EntradaInteractiva(io.StringIO):
    def isatty(self):
        return True


class Terminal(unittest.TestCase):
    def interfaz(self, teclas):
        return InterfazTerminal(EntradaInteractiva(), io.StringIO(), teclado=lambda: TecladoFalso(teclas))

    def test_elige_antes_de_que_se_acabe_el_tiempo(self):
        self.assertEqual(self.interfaz(["2", "\r"]).elegir(["a", "b"], 5), 1)

    def test_corrige_con_borrar_e_ignora_lo_invalido(self):
        self.assertEqual(self.interfaz(["9", "\b", "x", "1", "\r"]).elegir(["a", "b"], 5), 0)

    def test_numero_fuera_de_rango_no_elige_y_se_acaba_el_tiempo(self):
        self.assertIsNone(self.interfaz(["7", "\r"]).elegir(["a", "b"], 1))

    def test_ctrl_c_interrumpe(self):
        with self.assertRaises(KeyboardInterrupt):
            self.interfaz(["\x03"]).elegir(["a", "b"], 5)

    def test_sin_terminal_lee_lineas_sin_cuenta_regresiva(self):
        interfaz = InterfazTerminal(io.StringIO("9\n2\n"), io.StringIO())
        self.assertEqual(interfaz.elegir(["a", "b"], 5), 1)


class Progresos(ConProgreso):
    def test_archivo_danado_no_rompe_el_juego(self):
        self.ruta.write_text("{esto no es json", encoding="utf-8")
        self.assertEqual(Progreso(self.ruta).partidas_terminadas, 0)

    def test_informe_cuenta_finales_de_partidas_anteriores(self):
        motor, _ = self.motor(lambda m, o: 0)
        motor.progreso.finales.add("La calle")
        motor.progreso.finales.add("El himno nacional")
        lineas = informe_capitulo(HISTORIA, motor.partida, "rescate", "El himno nacional", motor.progreso)
        self.assertIn("CAMINOS NO TOMADOS: 13 de 15", lineas)


if __name__ == "__main__":
    unittest.main()
