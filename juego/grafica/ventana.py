"""Ventana del juego, esta la crea pygame, y el resto de la interfaz dibuja en su lienzo de 1280 × 720."""

import math

import pygame

from juego.grafica import recursos
from juego.grafica.recursos import ALTO, AMBAR, ANCHO, BLANCO, GRIS, GRIS_OSCURO, NEGRO, PANEL

TECLAS_AVANZAR = (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER)
TECLAS_NUMERO = {pygame.K_1 + i: i for i in range(9)} | {pygame.K_KP1 + i: i for i in range(9)}


class SalirAlMenu(Exception):
    """El jugador pidió volver al menú principal a mitad de la partida."""


class Entrada:
    """Lo que hizo el jugador durante un cuadro."""

    def __init__(self):
        self.clic = None
        self.teclas = []
        self.texto = ""
        self.escape = False

    @property
    def avanzar(self):
        return self.clic is not None or any(tecla in TECLAS_AVANZAR for tecla in self.teclas)

    def numero(self):
        """Índice de la opción elegida con las teclas 1 a 9, o None."""
        for tecla in self.teclas:
            if tecla in TECLAS_NUMERO:
                return TECLAS_NUMERO[tecla]
        return None


class Ventana:
    def __init__(self, opciones):
        # Va antes de pygame.init(): si no, el audio se abre a 44100 Hz en estéreo y los sonidos,
        # sintetizados a 22050 Hz en mono, suenan cuatro veces más rápido y dos octavas más agudos.
        pygame.mixer.pre_init(recursos.FRECUENCIA, -16, 1, 512)
        pygame.init()
        pygame.display.set_caption("Black Museum")
        self.opciones = opciones
        self.lienzo = pygame.Surface((ANCHO, ALTO))
        self.sonidos = recursos.Sonidos(opciones)
        self.tiempo = 0.0        # Segundos de juego, que no avanzan durante la pausa.
        self.congelado = False
        self.raton = (0, 0)
        self._reloj = pygame.time.Clock()
        self._escala, self._desplazamiento = 1.0, (0, 0)
        self._crear_pantalla()
        pygame.key.start_text_input()

    def _crear_pantalla(self):
        if self.opciones.pantalla_completa:
            self.pantalla = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            self.pantalla = pygame.display.set_mode((ANCHO, ALTO), pygame.RESIZABLE)

    def alternar_pantalla_completa(self):
        self.opciones.pantalla_completa = not self.opciones.pantalla_completa
        self.opciones.guardar()
        self._crear_pantalla()

    def _a_lienzo(self, posicion):
        x = (posicion[0] - self._desplazamiento[0]) / self._escala
        y = (posicion[1] - self._desplazamiento[1]) / self._escala
        return (x, y)

    def eventos(self):
        """Lee lo que pasó desde el cuadro anterior. Cerrar la ventana termina el juego."""
        entrada = Entrada()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                raise KeyboardInterrupt
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_F11:
                    self.alternar_pantalla_completa()
                elif evento.key == pygame.K_ESCAPE:
                    entrada.escape = True
                else:
                    entrada.teclas.append(evento.key)
            elif evento.type == pygame.TEXTINPUT:
                entrada.texto += evento.text
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                entrada.clic = self._a_lienzo(evento.pos)
        self.raton = self._a_lienzo(pygame.mouse.get_pos())
        return entrada

    def presentar(self):
        """Lleva el lienzo a la pantalla, centrado y sin deformarlo, y espera al siguiente cuadro."""
        ancho, alto = self.pantalla.get_size()
        self._escala = min(ancho / ANCHO, alto / ALTO)
        tamano = (int(ANCHO * self._escala), int(ALTO * self._escala))
        self._desplazamiento = ((ancho - tamano[0]) // 2, (alto - tamano[1]) // 2)
        self.pantalla.fill((0, 0, 0))
        if tamano == (ANCHO, ALTO):
            self.pantalla.blit(self.lienzo, self._desplazamiento)
        else:
            self.pantalla.blit(pygame.transform.smoothscale(self.lienzo, tamano), self._desplazamiento)
        pygame.display.flip()
        transcurrido = min(self._reloj.tick(60) / 1000, 0.1)
        if not self.congelado:
            self.tiempo += transcurrido

    def cerrar(self):
        pygame.quit()


# piezas de dibujo compartidas

_espaciados = {}


def texto_espaciado(tipografia, texto, color, espacio):
    """Texto con separación entre letras, para títulos y encabezados."""
    clave = (id(tipografia), texto, color, espacio)
    if clave not in _espaciados:
        letras = [tipografia.render(letra, True, color) for letra in texto]
        ancho = sum(letra.get_width() for letra in letras) + espacio * max(0, len(letras) - 1)
        superficie = pygame.Surface((max(1, ancho), tipografia.get_height()), pygame.SRCALPHA)
        x = 0
        for letra in letras:
            superficie.blit(letra, (x, 0))
            x += letra.get_width() + espacio
        _espaciados[clave] = superficie
    return _espaciados[clave]


def velo(lienzo, rect, color, alfa, radio=0):
    """Rectángulo semitransparente."""
    capa = pygame.Surface((rect[2], rect[3]), pygame.SRCALPHA)
    pygame.draw.rect(capa, (*color, alfa), (0, 0, rect[2], rect[3]), border_radius=radio)
    lienzo.blit(capa, (rect[0], rect[1]))


def indicador(lienzo, x, y, tiempo):
    """Triángulo que parpadea cuando el juego espera al jugador."""
    if int(tiempo * 2) % 2 == 0:
        pygame.draw.polygon(lienzo, AMBAR, [(x - 8, y), (x + 8, y), (x, y + 9)])


class Botones:
    """Lista vertical de botones con texto ajustado, que se elige con el ratón o con el teclado."""

    def __init__(self, textos, ancho=820, centro_x=ANCHO // 2, base_y=432, numerados=True, alto_maximo=372):
        self.numerados = numerados
        for tamano, relleno in ((22, 12), (19, 9), (17, 7)):
            self.tipografia = recursos.fuente("serif", tamano)
            alto_linea = self.tipografia.get_linesize()
            margen = 58 if numerados else 28
            self.lineas = [recursos.envolver(self.tipografia, texto, ancho - margen - 24) for texto in textos]
            altos = [len(lineas) * alto_linea + relleno * 2 for lineas in self.lineas]
            if sum(altos) + 8 * (len(altos) - 1) <= alto_maximo:
                break
        self.relleno, self.alto_linea, self.margen = relleno, alto_linea, margen
        y = base_y - (sum(altos) + 8 * (len(altos) - 1))
        self.rects = []
        for alto in altos:
            self.rects.append(pygame.Rect(centro_x - ancho // 2, y, ancho, alto))
            y += alto + 8
        self.cima = self.rects[0].top if self.rects else base_y
        self.seleccion = None  # Botón resaltado con las flechas.

    def bajo(self, punto):
        for indice, rect in enumerate(self.rects):
            if rect.collidepoint(punto):
                return indice
        return None

    def elegido(self, entrada, raton):
        """Índice del botón elegido en este cuadro, o None."""
        if entrada.clic is not None and self.bajo(entrada.clic) is not None:
            return self.bajo(entrada.clic)
        numero = entrada.numero()
        if self.numerados and numero is not None and numero < len(self.rects):
            return numero
        for tecla in entrada.teclas:
            if tecla in (pygame.K_DOWN, pygame.K_UP):
                paso = 1 if tecla == pygame.K_DOWN else -1
                inicio = -1 if self.seleccion is None and paso == 1 else (self.seleccion or 0)
                self.seleccion = (inicio + paso) % len(self.rects)
            elif tecla in (pygame.K_RETURN, pygame.K_KP_ENTER) and self.seleccion is not None:
                return self.seleccion
        return None

    def dibujar(self, lienzo, raton, aparicion=1.0):
        encima = self.bajo(raton)
        for indice, rect in enumerate(self.rects):
            activo = indice == encima or (encima is None and indice == self.seleccion)
            alfa = int(min(1.0, max(0.0, aparicion * len(self.rects) - indice)) * 255)
            if alfa <= 0:
                continue
            capa = pygame.Surface(rect.size, pygame.SRCALPHA)
            pygame.draw.rect(capa, (*(PANEL if not activo else (38, 32, 22)), 232), capa.get_rect(), border_radius=4)
            pygame.draw.rect(capa, AMBAR if activo else (70, 70, 64), capa.get_rect(), 1, border_radius=4)
            if self.numerados:
                numero = recursos.fuente("mono", 16).render(str(indice + 1), True, AMBAR if activo else GRIS_OSCURO)
                capa.blit(numero, (20, (rect.height - numero.get_height()) // 2))
            for fila, linea in enumerate(self.lineas[indice]):
                imagen = self.tipografia.render(linea, True, BLANCO if activo else GRIS)
                capa.blit(imagen, (self.margen, self.relleno + fila * self.alto_linea))
            capa.set_alpha(alfa)
            lienzo.blit(capa, rect.topleft)


def estrella(lienzo, centro, radio, color, relleno=1.0):
    """Estrella de cinco puntas. `relleno` de 0 a 1 la pinta de izquierda a derecha."""
    puntos = []
    for i in range(10):
        angulo = -math.pi / 2 + i * math.pi / 5
        distancia = radio if i % 2 == 0 else radio * 0.45
        puntos.append((centro[0] + math.cos(angulo) * distancia, centro[1] + math.sin(angulo) * distancia))
    pygame.draw.polygon(lienzo, (64, 64, 58), puntos, 1)
    if relleno > 0:
        anterior = lienzo.get_clip()
        lienzo.set_clip(pygame.Rect(centro[0] - radio, centro[1] - radio, int(radio * 2 * relleno), radio * 2))
        pygame.draw.polygon(lienzo, color, puntos)
        lienzo.set_clip(anterior)


def limpiar(lienzo):
    lienzo.fill(NEGRO)
