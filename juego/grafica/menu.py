"""Menú principal, lista de finales descubiertos y opciones."""

import math

import pygame

from juego.grafica import recursos
from juego.grafica.recursos import ALTO, AMBAR, ANCHO, BLANCO, GRIS, GRIS_OSCURO, NEGRO, VELOCIDADES
from juego.grafica.ventana import Botones, texto_espaciado, velo

FONDO_DEL_MENU = "museo_calle"
CAPITULOS = ("rescate", "llamada", "numero", "museo")


class Menu:
    """Pantallas fuera de la partida: inicio, finales descubiertos y opciones."""

    def __init__(self, ventana, historia, progreso, opciones):
        self.v = ventana
        self.historia = historia
        self.progreso = progreso
        self.opciones = opciones
        self._vineta = recursos.vineta()

    # dibujo

    def _fondo(self, oscuridad=90):
        lienzo = self.v.lienzo
        imagen = recursos.fondo(FONDO_DEL_MENU)
        sobra_x, sobra_y = imagen.get_width() - ANCHO, imagen.get_height() - ALTO
        lienzo.blit(imagen, (-sobra_x * (0.5 + 0.5 * math.sin(self.v.tiempo * 0.09)),
                             -sobra_y * (0.5 + 0.5 * math.cos(self.v.tiempo * 0.06))))
        lienzo.blit(self._vineta, (0, 0))
        velo(lienzo, (0, 0, ANCHO, ALTO), NEGRO, oscuridad)

    def _titulo_de_pantalla(self, texto):
        imagen = texto_espaciado(recursos.fuente("serif", 34), texto, BLANCO, 8)
        self.v.lienzo.blit(imagen, (90, 64))
        pygame.draw.line(self.v.lienzo, AMBAR, (90, 118), (220, 118), 2)

    def _pie(self, texto):
        imagen = recursos.fuente("sans", 14).render(texto, True, GRIS_OSCURO)
        self.v.lienzo.blit(imagen, (90, ALTO - 44))

    def _descubiertos(self):
        total = sum(len(self.historia.finales_de(capitulo)) for capitulo in CAPITULOS)
        return len(self.progreso.finales), total

    # pantallas

    def principal(self):
        """Devuelve «jugar» o «salir»."""
        while True:
            vistos, total = self._descubiertos()
            botones = Botones(["Nueva partida", f"Finales descubiertos   {vistos} / {total}", "Opciones", "Salir"],
                              ancho=440, centro_x=310, base_y=610, numerados=False)
            elegido = None
            while elegido is None:
                entrada = self.v.eventos()
                elegido = botones.elegido(entrada, self.v.raton)
                self._fondo()
                lienzo = self.v.lienzo
                aparicion = min(1.0, self.v.tiempo / 1.5)
                titulo = texto_espaciado(recursos.fuente("serif", 76), "BLACK MUSEUM", BLANCO, 12)
                titulo.set_alpha(int(255 * aparicion))
                lienzo.blit(titulo, (90, 150))
                sub = texto_espaciado(recursos.fuente("mono", 16), "CENTRAL TELEFÓNICA · 1931", AMBAR, 5)
                lienzo.blit(sub, (94, 250))
                lema = recursos.fuente("serif", 22).render("¿Y si hubieras estado ahí para decidir?", True, GRIS)
                lienzo.blit(lema, (94, 290))
                botones.dibujar(lienzo, self.v.raton)
                if self.progreso.partidas_terminadas:
                    nota = f"Partidas terminadas: {self.progreso.partidas_terminadas}"
                    self._pie(nota + "   ·   F11: pantalla completa")
                else:
                    self._pie("F11: pantalla completa   ·   Esc: pausa durante la partida")
                self.v.presentar()
            self.v.sonidos.tocar("clic")
            if elegido == 0:
                return "jugar"
            if elegido == 1:
                self._finales()
            elif elegido == 2:
                self._opciones()
            else:
                return "salir"

    def _finales(self):
        """Los títulos de los finales ya vistos, todos los demás aparecen como ???."""
        columnas = []
        for capitulo in CAPITULOS:
            titulos = self.historia.finales_de(capitulo)
            vistos = [titulo if titulo in self.progreso.finales else None for titulo in titulos]
            columnas.append((self.historia.capitulos[capitulo]["titulo"], vistos))
        volver = Botones(["Volver"], ancho=220, centro_x=ANCHO - 200, base_y=ALTO - 40, numerados=False)
        tipografia = recursos.fuente("serif", 18)
        while True:
            entrada = self.v.eventos()
            if entrada.escape or volver.elegido(entrada, self.v.raton) is not None or pygame.K_RETURN in entrada.teclas:
                return
            self._fondo(oscuridad=200)
            self._titulo_de_pantalla("FINALES DESCUBIERTOS")
            for numero, (titulo, finales) in enumerate(columnas):
                x = 90 + numero * 285
                cabecera = texto_espaciado(recursos.fuente("mono", 15), titulo.upper(), AMBAR, 2)
                self.v.lienzo.blit(cabecera, (x, 150))
                cuenta = f"{sum(1 for final in finales if final)} / {len(finales)}"
                self.v.lienzo.blit(recursos.fuente("mono", 13).render(cuenta, True, GRIS_OSCURO), (x, 172))
                for fila, final in enumerate(finales):
                    imagen = tipografia.render(final or "???", True, BLANCO if final else (84, 84, 80))
                    self.v.lienzo.blit(imagen, (x, 200 + fila * 21))
            volver.dibujar(self.v.lienzo, self.v.raton)
            self.v.presentar()

    def _opciones(self):
        velocidades = list(VELOCIDADES)
        confirmar_borrado = False
        while True:
            textos = [
                f"Cuentas regresivas:   {'sí' if self.opciones.con_tiempo else 'no'}",
                f"Velocidad del texto:   {self.opciones.velocidad}",
                f"Pantalla completa:   {'sí' if self.opciones.pantalla_completa else 'no'}",
                f"Sonido:   {'sí' if self.opciones.sonido else 'no'}",
                "¿Seguro? Se olvidan los finales descubiertos" if confirmar_borrado else "Borrar progreso",
                "Volver",
            ]
            botones = Botones(textos, ancho=560, centro_x=370, base_y=560, numerados=False)
            elegido = None
            while elegido is None:
                entrada = self.v.eventos()
                if entrada.escape:
                    elegido = 5
                    break
                elegido = botones.elegido(entrada, self.v.raton)
                self._fondo(oscuridad=200)
                self._titulo_de_pantalla("OPCIONES")
                botones.dibujar(self.v.lienzo, self.v.raton)
                self.v.presentar()
            self.v.sonidos.tocar("clic")
            if elegido == 0:
                self.opciones.con_tiempo = not self.opciones.con_tiempo
            elif elegido == 1:
                siguiente = (velocidades.index(self.opciones.velocidad) + 1) % len(velocidades)
                self.opciones.velocidad = velocidades[siguiente]
            elif elegido == 2:
                self.v.alternar_pantalla_completa()
            elif elegido == 3:
                self.opciones.sonido = not self.opciones.sonido
            elif elegido == 4:
                if confirmar_borrado:
                    self.progreso.borrar()
                confirmar_borrado = not confirmar_borrado
                continue
            else:
                self.opciones.guardar()
                return
            confirmar_borrado = False
            self.opciones.guardar()
