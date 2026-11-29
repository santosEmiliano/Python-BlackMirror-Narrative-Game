"""La interfaz del motor dibujada en una ventana."""

import math
import random
import textwrap

import pygame

from juego.grafica import cinematicas, recursos
from juego.grafica.escenas import CINEMATICAS_DE_DECISION, CINEMATICAS_DE_ENTRADA, fondo_de
from juego.grafica.recursos import ALTO, AMBAR, ANCHO, BLANCO, GRIS, GRIS_OSCURO, NEGRO, PANEL, ROJO
from juego.grafica.ventana import Botones, SalirAlMenu, estrella, indicador, texto_espaciado, velo
from juego.interfaz import Interfaz
from juego.partida import KARMA_MAXIMO

PANEL_RECT = pygame.Rect(70, 452, 1140, 240)
TEXTO_X, TEXTO_Y, TEXTO_ANCHO = 112, 474, 1056
ALTO_TEXTO = 200
FUNDIDO_FONDO = 0.8
DURACION_AVISO = 6.0
COLUMNAS_DOCUMENTO, FILAS_DOCUMENTO = 86, 21
ESPERA_ANTES_DE_ELEGIR = 0.25  # Evita elegir sin querer con el clic que pasaba el texto.


class Linea:
    def __init__(self, texto, tipografia, color):
        self.texto, self.tipografia, self.color = texto, tipografia, color


def _estilo(parrafo):
    """Tipografía y color de un párrafo según el tipo que es, es decir, diálogo, mensaje de teléfono o narración."""
    limpio = parrafo.strip()
    letras = [letra for letra in limpio if letra.isalpha()]
    if limpio.startswith("«") or (len(letras) > 3 and all(letra.isupper() for letra in letras)):
        return recursos.fuente("mono", 21), AMBAR
    if limpio.startswith("—"):
        return recursos.fuente("serif", 25), BLANCO
    return recursos.fuente("serif", 25), GRIS


def _paginar(parrafos):
    """Reparte los párrafos en páginas que caben en el panel. Una página es una lista de líneas y saltos (None)."""
    paginas, pagina, alto = [], [], 0
    for parrafo in parrafos:
        tipografia, color = _estilo(parrafo)
        for numero, texto in enumerate(recursos.envolver(tipografia, parrafo, TEXTO_ANCHO)):
            alto_linea = tipografia.get_linesize() + 3
            if alto + alto_linea > ALTO_TEXTO and pagina:
                paginas.append(pagina)
                pagina, alto = [], 0
            if numero == 0 and pagina:
                pagina.append(None)
                alto += 10
            pagina.append(Linea(texto, tipografia, color))
            alto += alto_linea
    if pagina:
        paginas.append(pagina)
    return paginas


def _lineas_de_documento(texto):
    """Ajusta un informe al ancho del documento sin modificar su formato, como la terminal."""
    lineas = []
    for linea in texto.split("\n"):
        contenido = linea.lstrip()
        if not contenido:
            lineas.append("")
            continue
        sangria = " " * (len(linea) - len(contenido))
        vineta = contenido.split(" ", 1)[0]
        colgante = " " * (len(vineta) + 1) if vineta == "·" or vineta.rstrip(".").isdigit() else ""
        lineas += textwrap.wrap(contenido, COLUMNAS_DOCUMENTO, initial_indent=sangria,
                                subsequent_indent=sangria + colgante)
    return lineas


class InterfazGrafica(Interfaz):
    """La misma interfaz que la terminal, pero dibujada en la ventana de pygame."""

    def __init__(self, ventana, opciones):
        self.v = ventana
        self.opciones = opciones
        self._vineta = recursos.vineta()
        self._fondo, self._fondo_anterior, self._cambio_de_fondo = "negro", None, -10.0
        self._encabezado = ""
        self._pagina, self._inicio_pagina = None, 0.0
        self._pendiente = False     # Hay algo en pantalla que el jugador todavía no ha dado por leído.
        self._cartel, self._inicio_cartel = None, 0.0
        self._avisos = []
        self._partida = None
        self._nodo = None
        self._cinematicas_vistas = set()
        self._en_cinematicas = 0.0  # Segundos de cinemáticas, que no cuentan como tiempo de decidir.

    # dibujo

    def _dibujar_fondo(self, lienzo, identificador, alfa=255):
        imagen = recursos.fondo(identificador)
        sobra_x, sobra_y = imagen.get_width() - ANCHO, imagen.get_height() - ALTO
        x = sobra_x * (0.5 + 0.5 * math.sin(self.v.tiempo * 0.07))
        y = sobra_y * (0.5 + 0.5 * math.cos(self.v.tiempo * 0.05))
        imagen.set_alpha(alfa)
        lienzo.blit(imagen, (-x, -y))
        imagen.set_alpha(255)

    def _dibujar_escena(self):
        lienzo, tiempo = self.v.lienzo, self.v.tiempo
        mezcla = min(1.0, (tiempo - self._cambio_de_fondo) / FUNDIDO_FONDO)
        if mezcla < 1.0 and self._fondo_anterior:
            self._dibujar_fondo(lienzo, self._fondo_anterior)
            self._dibujar_fondo(lienzo, self._fondo, int(255 * mezcla))
        else:
            self._dibujar_fondo(lienzo, self._fondo)
        lienzo.blit(self._vineta, (0, 0))
        self._dibujar_cabecera(lienzo)
        if self._pagina:
            self._dibujar_panel(lienzo)
        if self._cartel:
            self._dibujar_cartel(lienzo)

    def _dibujar_cabecera(self, lienzo):
        if self._encabezado:
            pygame.draw.rect(lienzo, AMBAR, (40, 33, 8, 8))
            imagen = texto_espaciado(recursos.fuente("mono", 15), self._encabezado, (206, 202, 190), 2)
            lienzo.blit(imagen, (60, 28))
        if self._partida is not None:
            for i in range(int(KARMA_MAXIMO)):
                relleno = min(1.0, max(0.0, self._partida.karma - i))
                estrella(lienzo, (ANCHO - 150 + i * 26, 37), 10, AMBAR, relleno)

    def _letras_visibles(self):
        velocidad = recursos.VELOCIDADES[self.opciones.velocidad]
        if not velocidad:
            return None
        return int((self.v.tiempo - self._inicio_pagina) * velocidad)

    def _pagina_completa(self):
        visibles = self._letras_visibles()
        return visibles is None or visibles >= sum(len(linea.texto) for linea in self._pagina if linea)

    def _dibujar_panel(self, lienzo):
        velo(lienzo, PANEL_RECT, PANEL, 214, radio=6)
        pygame.draw.line(lienzo, AMBAR, (PANEL_RECT.left + 22, PANEL_RECT.top), (PANEL_RECT.left + 150, PANEL_RECT.top), 2)
        restantes = self._letras_visibles()
        y = TEXTO_Y
        for linea in self._pagina:
            if linea is None:
                y += 10
                continue
            texto = linea.texto if restantes is None else linea.texto[:max(0, restantes)]
            if texto:
                lienzo.blit(linea.tipografia.render(texto, True, linea.color), (TEXTO_X, y))
            if restantes is not None:
                restantes -= len(linea.texto)
            y += linea.tipografia.get_linesize() + 3

    def _dibujar_avisos(self, lienzo):
        self._avisos = [aviso for aviso in self._avisos if self.v.tiempo - aviso[0] < DURACION_AVISO]
        tipografia = recursos.fuente("mono", 17)
        y = 70
        for inicio, texto in self._avisos:
            edad = self.v.tiempo - inicio
            entrada = min(1.0, edad / 0.3)
            salida = min(1.0, (DURACION_AVISO - edad) / 0.5)
            lineas = recursos.envolver(tipografia, texto, 380)
            alto = 44 + len(lineas) * 22
            x = ANCHO - 440 + int((1 - entrada) * 60)
            velo(lienzo, (x, y, 420, alto), (14, 16, 17), int(236 * entrada * salida), radio=10)
            if salida >= 1.0:
                pygame.draw.rect(lienzo, (70, 96, 100), (x, y, 420, alto), 1, border_radius=10)
                lienzo.blit(recursos.fuente("sans", 13).render("Número desconocido", True, GRIS_OSCURO), (x + 18, y + 12))
                for fila, linea in enumerate(lineas):
                    lienzo.blit(tipografia.render(linea, True, (150, 214, 220)), (x + 18, y + 34 + fila * 22))
            y += alto + 10

    def _dibujar_cartel(self, lienzo):
        etiqueta, texto, color, glitch = self._cartel
        edad = self.v.tiempo - self._inicio_cartel
        aparicion = min(1.0, edad / 0.35)
        velo(lienzo, (0, 0, ANCHO, ALTO), NEGRO, int(170 * aparicion))
        velo(lienzo, (0, 250, ANCHO, 190), (0, 0, 0), int(235 * aparicion))
        pygame.draw.line(lienzo, color, (0, 250), (ANCHO, 250), 1)
        pygame.draw.line(lienzo, color, (0, 440), (ANCHO, 440), 1)
        if etiqueta:
            imagen = texto_espaciado(recursos.fuente("mono", 17), etiqueta, GRIS, 5)
            lienzo.blit(imagen, ((ANCHO - imagen.get_width()) // 2, 276))
        tamano = 58
        while tamano > 26 and recursos.fuente("serif", tamano).size(texto)[0] + 6 * len(texto) > ANCHO - 120:
            tamano -= 4
        grande = texto_espaciado(recursos.fuente("serif", tamano), texto, color, 6)
        x, y = (ANCHO - grande.get_width()) // 2, 345 - grande.get_height() // 2 + (10 if etiqueta else 0)
        if glitch and edad < 1.2:
            for _ in range(5):
                franja = random.randint(250, 438)
                velo(lienzo, (0, franja, ANCHO, 2), ROJO, random.randint(40, 140))
            fantasma = texto_espaciado(recursos.fuente("serif", tamano), texto, (60, 200, 210), 6)
            lienzo.blit(fantasma, (x + random.randint(-9, 9), y + random.randint(-2, 2)))
            x += random.randint(-4, 4)
        lienzo.blit(grande, (x, y))
        if glitch:
            barra = pygame.Rect(ANCHO // 2 - 160, 408, 320, 4)
            pygame.draw.rect(lienzo, (60, 22, 20), barra)
            pygame.draw.rect(lienzo, ROJO, (barra.x, barra.y, int(320 * min(1.0, edad / 2.4)), 4))
            sub = recursos.fuente("mono", 17).render("Asignando uno nuevo…", True, GRIS)
            lienzo.blit(sub, ((ANCHO - sub.get_width()) // 2, 378))

    # ciclo de cuadros

    def _cuadro(self, encima=None):
        """Dibuja un cuadro y devuelve lo que hizo el jugador. Esc abre la pausa."""
        entrada = self.v.eventos()
        if entrada.escape:
            self._pausa()
            entrada = self.v.eventos()
            entrada.clic, entrada.teclas = None, []
        self._dibujar_escena()
        if encima:
            encima(self.v.lienzo)
        self._dibujar_avisos(self.v.lienzo)
        self.v.presentar()
        return entrada

    def _esperar(self, encima=None):
        """Espera a que el jugador haga clic o presione Espacio o Enter."""
        def con_indicador(lienzo):
            if encima:
                encima(lienzo)
            if self._cartel:
                indicador(lienzo, ANCHO // 2, 462, self.v.tiempo)
            elif self._pagina:
                indicador(lienzo, PANEL_RECT.right - 34, PANEL_RECT.bottom - 26, self.v.tiempo)
            else:
                indicador(lienzo, ANCHO // 2, ALTO - 48, self.v.tiempo)
        while not self._cuadro(con_indicador).avanzar:
            pass

    def _reconocer(self):
        """Antes de cambiar lo que hay en pantalla, deja que el jugador termine de leerlo."""
        if self._pendiente or self._cartel:
            self._esperar()
        self._pendiente = False
        self._cartel = None

    def _pausa(self):
        self.v.congelado = True
        botones = Botones(["Continuar", "Volver al menú principal", "Salir del juego"],
                          ancho=420, base_y=470, numerados=False)
        try:
            while True:
                entrada = self.v.eventos()
                elegido = 0 if entrada.escape else botones.elegido(entrada, self.v.raton)
                if elegido == 0:
                    return
                if elegido == 1:
                    raise SalirAlMenu
                if elegido == 2:
                    raise KeyboardInterrupt
                self._dibujar_escena()
                velo(self.v.lienzo, (0, 0, ANCHO, ALTO), NEGRO, 190)
                titulo = texto_espaciado(recursos.fuente("serif", 40), "PAUSA", BLANCO, 10)
                self.v.lienzo.blit(titulo, ((ANCHO - titulo.get_width()) // 2, 210))
                botones.dibujar(self.v.lienzo, self.v.raton)
                self.v.presentar()
        finally:
            self.v.congelado = False

    def _cinematica(self, catalogo):
        planos = catalogo.get(self._nodo)
        clave = (id(catalogo), self._nodo)
        if planos and clave not in self._cinematicas_vistas:
            self._cinematicas_vistas.add(clave)
            antes = self.v.tiempo
            cinematicas.reproducir(self.v, planos)
            self._en_cinematicas += self.v.tiempo - antes
            self._cambio_de_fondo = self.v.tiempo - FUNDIDO_FONDO / 2

    # lo que pide el motor

    def reloj(self):
        """Tiempo de juego sin pausas ni cinemáticas, para medir cuánto tarda el jugador en decidir."""
        return self.v.tiempo - self._en_cinematicas

    def escena(self, nodo, partida):
        self._reconocer()
        self._partida, self._nodo = partida, nodo["id"]
        self._pagina, self._encabezado = None, ""
        nuevo = fondo_de(nodo)
        if nuevo != self._fondo:
            self._fondo_anterior, self._fondo, self._cambio_de_fondo = self._fondo, nuevo, self.v.tiempo
        self._cinematica(CINEMATICAS_DE_ENTRADA)

    def encabezado(self, texto):
        self._reconocer()
        self._encabezado = texto.upper()

    def parrafos(self, parrafos):
        self._reconocer()
        tramo = []
        for parrafo in list(parrafos) + [None]:
            if parrafo is not None and "\n" not in parrafo:
                tramo.append(parrafo)
                continue
            if tramo:
                self._mostrar_paginas(_paginar(tramo), deja_la_ultima=parrafo is None)
                tramo = []
            if parrafo is not None:
                if self._pendiente:
                    self._reconocer()
                self._documento(parrafo)

    def _mostrar_paginas(self, paginas, deja_la_ultima):
        """Escribe cada página letra por letra. La última se queda en pantalla para las opciones."""
        for numero, pagina in enumerate(paginas):
            self._pagina, self._inicio_pagina = pagina, self.v.tiempo
            ultima = numero == len(paginas) - 1
            while True:
                completa = self._pagina_completa()
                if completa and ultima and deja_la_ultima:
                    break
                encima = None
                if completa:
                    encima = lambda lienzo: indicador(lienzo, PANEL_RECT.right - 34, PANEL_RECT.bottom - 26, self.v.tiempo)
                if self._cuadro(encima).avanzar:
                    if completa:
                        break
                    self._inicio_pagina = -1e9
        self._pendiente = deja_la_ultima

    def _documento(self, texto):
        """Informes y registros, es decir, un documento a pantalla casi completa, por páginas."""
        lineas = _lineas_de_documento(texto)
        paginas = [lineas[i:i + FILAS_DOCUMENTO] for i in range(0, len(lineas), FILAS_DOCUMENTO)]
        tipografia = recursos.fuente("mono", 18)
        for numero, pagina in enumerate(paginas):
            def dibujar(lienzo, pagina=pagina, numero=numero):
                velo(lienzo, (0, 0, ANCHO, ALTO), NEGRO, 150)
                velo(lienzo, (110, 56, 1060, 608), (9, 11, 12), 244, radio=6)
                pygame.draw.rect(lienzo, (64, 64, 58), (110, 56, 1060, 608), 1, border_radius=6)
                pygame.draw.line(lienzo, AMBAR, (132, 56), (260, 56), 2)
                for fila, linea in enumerate(pagina):
                    titulo = linea.strip() and linea == linea.upper() and not linea.startswith(" ")
                    imagen = tipografia.render(linea, True, AMBAR if titulo else (198, 196, 186))
                    lienzo.blit(imagen, (150, 84 + fila * 26))
                if len(paginas) > 1:
                    pie = recursos.fuente("mono", 14).render(f"{numero + 1} / {len(paginas)}", True, GRIS_OSCURO)
                    lienzo.blit(pie, (150, 636))
                indicador(lienzo, 1136, 638, self.v.tiempo)
            while not self._cuadro(dibujar).avanzar:
                pass

    def alerta(self, texto):
        self._reconocer()
        if texto.startswith("SUJETO PERDIDO"):
            self._cartel = ("", "SUJETO PERDIDO", ROJO, True)
            self.v.sonidos.tocar("golpe")
        elif texto.startswith("Mensaje enviado:"):
            self._cartel = ("MENSAJE ENVIADO", texto.split(":", 1)[1].strip(), AMBAR, False)
            self.v.sonidos.tocar("zumbido")
        elif texto.startswith("FIN:"):
            self._cartel = ("FIN", texto.split(":", 1)[1].strip().upper(), BLANCO, False)
            self.v.sonidos.tocar("golpe")
        else:
            self._cartel = ("", texto, ROJO, False)
        self._inicio_cartel = self.v.tiempo
        while self.v.tiempo - self._inicio_cartel < 1.3:
            self._cuadro()

    def sms(self, texto):
        self._avisos.append((self.v.tiempo, texto))
        self.v.sonidos.tocar("zumbido")

    def separador(self):
        self._reconocer()
        self._pagina, self._encabezado = None, ""

    def continuar(self):
        self._esperar()
        self._pendiente = False
        self._cartel = None

    def pregunta(self, texto):
        self._reconocer()
        botones = Botones(["Sí", "No"], ancho=360, base_y=430, numerados=False)
        etiqueta = recursos.fuente("serif", 28).render(texto, True, BLANCO)

        def dibujar(lienzo):
            velo(lienzo, (0, 0, ANCHO, ALTO), NEGRO, 150)
            lienzo.blit(etiqueta, ((ANCHO - etiqueta.get_width()) // 2, botones.cima - 70))
            botones.dibujar(lienzo, self.v.raton)

        while True:
            entrada = self._cuadro(dibujar)
            elegido = botones.elegido(entrada, self.v.raton)
            if pygame.K_s in entrada.teclas:
                elegido = 0
            if pygame.K_n in entrada.teclas:
                elegido = 1
            if elegido is not None:
                self.v.sonidos.tocar("clic")
                return elegido == 0

    def pedir_texto(self, indicacion):
        if self._cartel:
            self._reconocer()
        self._pendiente = False
        escrito = ""
        caja = pygame.Rect(ANCHO // 2 - 280, 330, 560, 58)

        def dibujar(lienzo):
            velo(lienzo, (caja.x - 30, caja.y - 62, caja.width + 60, 150), (8, 10, 11), 226, radio=6)
            etiqueta = texto_espaciado(recursos.fuente("mono", 15), indicacion.upper(), AMBAR, 3)
            lienzo.blit(etiqueta, (caja.x, caja.y - 38))
            pygame.draw.rect(lienzo, (20, 22, 23), caja, border_radius=4)
            pygame.draw.rect(lienzo, AMBAR, caja, 1, border_radius=4)
            cursor = "▌" if int(self.v.tiempo * 2) % 2 == 0 else ""
            imagen = recursos.fuente("serif", 30).render(escrito, True, BLANCO)
            lienzo.blit(imagen, (caja.x + 18, caja.y + 10))
            if cursor:
                pygame.draw.rect(lienzo, AMBAR, (caja.x + 22 + imagen.get_width(), caja.y + 12, 2, 34))
            ayuda = recursos.fuente("sans", 14).render("Enter para confirmar", True, GRIS_OSCURO)
            lienzo.blit(ayuda, (caja.right - ayuda.get_width(), caja.bottom + 8))

        while True:
            entrada = self._cuadro(dibujar)
            escrito = (escrito + entrada.texto)[:40]
            if pygame.K_BACKSPACE in entrada.teclas:
                escrito = escrito[:-1]
            if any(tecla in (pygame.K_RETURN, pygame.K_KP_ENTER) for tecla in entrada.teclas):
                self.v.sonidos.tocar("clic")
                return escrito

    def elegir(self, opciones, segundos):
        if self._cartel:
            self._reconocer()
        self._pendiente = False
        self._cinematica(CINEMATICAS_DE_DECISION)
        base = 432 if self._pagina else 560
        botones = Botones(opciones, base_y=base)
        inicio = self.v.tiempo
        ultimo_tic = None

        def dibujar(lienzo):
            transcurrido = self.v.tiempo - inicio
            botones.dibujar(lienzo, self.v.raton, aparicion=min(1.0, transcurrido / 0.45))
            if segundos is not None:
                restante = max(0.0, segundos - transcurrido)
                urgente = restante <= 5
                ancho = botones.rects[0].width
                x, y = botones.rects[0].left, botones.cima - 22
                pygame.draw.rect(lienzo, (34, 34, 32), (x, y, ancho, 5))
                pygame.draw.rect(lienzo, ROJO if urgente else AMBAR, (x, y, int(ancho * restante / segundos), 5))
                reloj = recursos.fuente("mono", 18, True).render(f"{math.ceil(restante):>2} s", True, ROJO if urgente else AMBAR)
                lienzo.blit(reloj, (x + ancho - reloj.get_width(), y - 28))

        while True:
            entrada = self._cuadro(dibujar)
            transcurrido = self.v.tiempo - inicio
            if segundos is not None:
                restante = segundos - transcurrido
                if restante <= 0:
                    self.v.sonidos.tocar("golpe")
                    return None
                if restante <= 5 and math.ceil(restante) != ultimo_tic:
                    ultimo_tic = math.ceil(restante)
                    self.v.sonidos.tocar("tic")
            if transcurrido < ESPERA_ANTES_DE_ELEGIR:
                continue
            elegido = botones.elegido(entrada, self.v.raton)
            if elegido is not None:
                self.v.sonidos.tocar("clic")
                return elegido
