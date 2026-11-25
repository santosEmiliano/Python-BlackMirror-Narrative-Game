"""Reproductor de cinemáticas: Hace planos de un asset con movimiento de cámara, textos y efectos."""

import math
import random

import pygame

from juego.grafica import recursos
from juego.grafica.recursos import ALTO, AMBAR, ANCHO, BLANCO, GRIS, NEGRO, ROJO
from juego.grafica.ventana import texto_espaciado, velo

ALTO_FRANJA = 64
FUNDIDO_ENTRADA, FUNDIDO_SALIDA = 0.5, 0.4


def _suavizar(avance):
    return avance * avance * (3 - 2 * avance)


def _mezclar(inicio, fin, avance):
    return inicio + (fin - inicio) * avance


def _encuadre(imagen, zoom, foco):
    """Recorta la ilustración según el zoom y el foco, y la lleva al tamaño del lienzo."""
    ancho, alto = imagen.get_size()
    recorte_ancho, recorte_alto = ancho / zoom, alto / zoom
    x = min(max(foco[0] * ancho - recorte_ancho / 2, 0), ancho - recorte_ancho)
    y = min(max(foco[1] * alto - recorte_alto / 2, 0), alto - recorte_alto)
    recorte = imagen.subsurface(pygame.Rect(int(x), int(y), int(recorte_ancho), int(recorte_alto)))
    return pygame.transform.smoothscale(recorte, (ANCHO, ALTO))


def _dibujar_textos(lienzo, textos, segundo):
    mensajes = 0
    for inicio, estilo, texto in textos:
        if estilo == "sms":
            mensajes += 1
        if segundo < inicio:
            continue
        aparicion = min(1.0, (segundo - inicio) / 0.4)
        if estilo == "hora":
            imagen = texto_espaciado(recursos.fuente("mono", 28, True), texto, AMBAR, 3)
            posicion = (72, ALTO_FRANJA + 34)
        elif estilo == "titulo":
            imagen = texto_espaciado(recursos.fuente("serif", 46), texto, BLANCO, 8)
            posicion = ((ANCHO - imagen.get_width()) // 2, ALTO // 2 - 36)
        elif estilo == "sub":
            imagen = recursos.fuente("serif", 28).render(texto, True, (214, 210, 200))
            posicion = ((ANCHO - imagen.get_width()) // 2, ALTO - ALTO_FRANJA - 86)
            velo(lienzo, (posicion[0] - 28, posicion[1] - 8, imagen.get_width() + 56, imagen.get_height() + 16),
                 (0, 0, 0), int(150 * aparicion), radio=4)
        elif estilo == "grito":
            tamano = int(_mezclar(150, 120, aparicion))
            imagen = texto_espaciado(recursos.fuente("serif", tamano, True), texto, BLANCO, 10)
            posicion = ((ANCHO - imagen.get_width()) // 2, 400 - imagen.get_height() // 2)
        else:  # sms: se escribe letra por letra dentro de una burbuja
            visible = texto[:int((segundo - inicio) * 45) + 1]
            tipografia = recursos.fuente("mono", 21)
            ancho = tipografia.size(texto)[0] + 44
            x, y = (ANCHO - ancho) // 2, 236 + (mensajes - 1) * 74
            velo(lienzo, (x, y, ancho, 52), (16, 18, 19), int(230 * aparicion), radio=10)
            pygame.draw.rect(lienzo, (74, 74, 68), (x, y, ancho, 52), 1, border_radius=10)
            if mensajes == 1:
                etiqueta = recursos.fuente("sans", 14).render("Número desconocido", True, GRIS)
                lienzo.blit(etiqueta, (x + 4, y - 22))
            lienzo.blit(tipografia.render(visible, True, BLANCO), (x + 22, y + 13))
            continue
        imagen.set_alpha(int(255 * aparicion))
        lienzo.blit(imagen, posicion)
        imagen.set_alpha(255)


def _dibujar_plano(lienzo, plano, segundo):
    avance = _suavizar(min(1.0, segundo / plano["seg"]))
    efectos = plano["efectos"]
    if plano["fondo"]:
        zoom = _mezclar(plano["zoom"][0], plano["zoom"][1], avance)
        foco = (_mezclar(plano["foco"][0][0], plano["foco"][1][0], avance),
                _mezclar(plano["foco"][0][1], plano["foco"][1][1], avance))
        temblor = (random.randint(-5, 5), random.randint(-4, 4)) if "temblor" in efectos else (0, 0)
        lienzo.fill(NEGRO)
        lienzo.blit(_encuadre(recursos.original(plano["fondo"]), max(zoom, 1.02), foco), temblor)
    else:
        lienzo.fill(NEGRO)
    if "rojo" in efectos:
        velo(lienzo, (0, 0, ANCHO, ALTO), ROJO, int(46 + 34 * math.sin(segundo * 7)))
    if "ruido" in efectos:
        for _ in range(7):
            y = random.randint(0, ALTO)
            velo(lienzo, (0, y, ANCHO, random.randint(1, 3)), (220, 220, 220), random.randint(10, 34))
    if "destello" in efectos and segundo < 0.9:
        velo(lienzo, (0, 0, ANCHO, ALTO), (255, 255, 255), int(255 * (1 - segundo / 0.9)))

    _dibujar_textos(lienzo, plano["textos"], segundo)

    oscuridad = 0.0
    if segundo < FUNDIDO_ENTRADA and "destello" not in efectos:
        oscuridad = 1 - segundo / FUNDIDO_ENTRADA
    elif plano["seg"] - segundo < FUNDIDO_SALIDA:
        oscuridad = 1 - max(0.0, plano["seg"] - segundo) / FUNDIDO_SALIDA
    if oscuridad > 0:
        velo(lienzo, (0, 0, ANCHO, ALTO), NEGRO, int(255 * oscuridad))
    lienzo.fill((0, 0, 0), (0, 0, ANCHO, ALTO_FRANJA))
    lienzo.fill((0, 0, 0), (0, ALTO - ALTO_FRANJA, ANCHO, ALTO_FRANJA))
    ayuda = recursos.fuente("sans", 14).render("Espacio: siguiente   ·   Esc: saltar", True, (96, 96, 90))
    lienzo.blit(ayuda, (ANCHO - ayuda.get_width() - 28, ALTO - 42))


def reproducir(ventana, planos):
    """Muestra los planos uno tras otro. Espacio o clic pasa al siguiente, mientras que Esc salta toda la cinemática."""
    for plano in planos:
        if plano["sonido"]:
            ventana.sonidos.tocar(plano["sonido"])
        inicio = ventana.tiempo
        while ventana.tiempo - inicio < plano["seg"]:
            entrada = ventana.eventos()
            if entrada.escape:
                return
            if entrada.avanzar and ventana.tiempo - inicio > 0.3:
                break
            _dibujar_plano(ventana.lienzo, plano, ventana.tiempo - inicio)
            ventana.presentar()
