"""Imágenes, tipografías, sonidos y opciones de la ventana."""

import array
import json
import math
import os
import random
from pathlib import Path

import pygame

from juego.grafica.escenas import RESPALDOS

ANCHO, ALTO = 1280, 720
MARGEN_DE_DERIVA = 1.08  # Los fondos se escalan un poco de más para poder moverlos despacio.

RAIZ = Path(__file__).resolve().parent.parent.parent
CARPETA_FONDOS = RAIZ / "assets" / "fondos"
RUTA_OPCIONES = RAIZ / "guardado" / "opciones.json"

NEGRO = (6, 7, 8)
PANEL = (10, 12, 13)
BLANCO = (236, 232, 222)
GRIS = (176, 174, 166)
GRIS_OSCURO = (104, 104, 98)
AMBAR = (224, 168, 76)
ROJO = (206, 52, 44)
VERDE = (126, 168, 132)

_FAMILIAS = {
    "serif": "georgia,palatino,palatinolinotype,timesnewroman,dejavuserif",
    "mono": "menlo,consolas,couriernew,dejavusansmono",
    "sans": "helveticaneue,segoeui,arial,dejavusans",
}
_fuentes = {}
_fondos = {}
_originales = {}

VELOCIDADES = {"lenta": 45, "normal": 90, "rápida": 200, "instantánea": 0}


class Opciones:
    """Preferencias del jugador, guardadas entre sesiones."""

    def __init__(self, ruta=RUTA_OPCIONES):
        self.ruta = Path(ruta)
        self.con_tiempo = True
        self.velocidad = "normal"
        self.pantalla_completa = False
        self.sonido = True
        try:
            datos = json.loads(self.ruta.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            datos = {}
        if isinstance(datos, dict):
            for clave in ("con_tiempo", "pantalla_completa", "sonido"):
                if isinstance(datos.get(clave), bool):
                    setattr(self, clave, datos[clave])
            if datos.get("velocidad") in VELOCIDADES:
                self.velocidad = datos["velocidad"]

    def guardar(self):
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        datos = {"con_tiempo": self.con_tiempo, "velocidad": self.velocidad,
                 "pantalla_completa": self.pantalla_completa, "sonido": self.sonido}
        temporal = self.ruta.with_suffix(".tmp")
        temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(temporal, self.ruta)


def fuente(familia, tamano, negrita=False):
    clave = (familia, tamano, negrita)
    if clave not in _fuentes:
        _fuentes[clave] = pygame.font.SysFont(_FAMILIAS[familia], tamano, bold=negrita)
    return _fuentes[clave]


def envolver(tipografia, texto, ancho):
    """Parte un texto en líneas que caben en el ancho dado, en pixeles."""
    lineas, actual = [], ""
    for palabra in texto.split():
        candidata = f"{actual} {palabra}".strip()
        if actual and tipografia.size(candidata)[0] > ancho:
            lineas.append(actual)
            actual = palabra
        else:
            actual = candidata
    if actual:
        lineas.append(actual)
    return lineas or [""]


# fondos

def _ruta_existente(identificador):
    """Ruta de la ilustración, la de su respaldo, o None si no hay ninguna."""
    vistos = set()
    while identificador and identificador not in vistos:
        vistos.add(identificador)
        ruta = CARPETA_FONDOS / f"{identificador}.jpg"
        if ruta.exists():
            return ruta
        identificador = RESPALDOS.get(identificador)
    return None


def _provisional(identificador):
    """Fondo oscuro con cables, para los lugares que todavía no tienen ilustración."""
    azar = random.Random(identificador)
    tono = {"r": (30, 34, 46), "l": (44, 42, 30), "n": (28, 40, 36)}.get(identificador[:1], (30, 32, 32))
    pequeno = pygame.Surface((2, 64))
    for y in range(64):
        brillo = 0.25 + 0.75 * math.sin(math.pi * y / 64) ** 2
        pequeno.fill([int(c * brillo) for c in tono], (0, y, 2, 1))
    superficie = pygame.transform.smoothscale(pequeno, (ANCHO, ALTO))
    for _ in range(14):
        x = azar.randint(0, ANCHO)
        puntos = [(x + azar.randint(-90, 90) * paso / 6, ALTO * paso / 6) for paso in range(7)]
        pygame.draw.lines(superficie, [max(0, c - 18) for c in tono], False, puntos, azar.randint(1, 3))
    return superficie


def original(identificador):
    """La ilustración a su tamaño real, para los encuadres de las cinemáticas."""
    if identificador not in _originales:
        ruta = _ruta_existente(identificador)
        if identificador in (None, "negro"):
            imagen = pygame.Surface((ANCHO, ALTO))
            imagen.fill(NEGRO)
        elif ruta:
            imagen = pygame.image.load(str(ruta)).convert()
        else:
            imagen = _provisional(identificador)
        _originales[identificador] = imagen
    return _originales[identificador]


def fondo(identificador):
    """La ilustración escalada para cubrir la pantalla con margen."""
    if identificador not in _fondos:
        tamano = (int(ANCHO * MARGEN_DE_DERIVA), int(ALTO * MARGEN_DE_DERIVA))
        _fondos[identificador] = pygame.transform.smoothscale(original(identificador), tamano)
    return _fondos[identificador]


def tiene_ilustracion(identificador):
    return _ruta_existente(identificador) is not None


def vineta():
    """Oscurece los bordes y la parte baja para que el texto se lea sobre cualquier fondo."""
    pequena = pygame.Surface((160, 90), pygame.SRCALPHA)
    for y in range(90):
        for x in range(160):
            distancia = math.hypot((x - 80) / 80, (y - 45) / 45)
            borde = max(0.0, distancia - 0.55) * 190
            abajo = max(0.0, (y - 48) / 42) ** 1.4 * 170
            pequena.set_at((x, y), (0, 0, 0, int(min(235, borde + abajo))))
    return pygame.transform.smoothscale(pequena, (ANCHO, ALTO))


# sonidos

FRECUENCIA = 22050


def _onda(frecuencia, segundos, volumen, cuadrada=False, pulsos=0, armonicos=1, sostenida=False):
    """Una onda sintetizada. Por defecto se apaga poco a poco.

    `armonicos` suma los múltiplos de la frecuencia, cada uno más bajo, para que un grave se oiga en
    bocinas de laptop. `sostenida` mantiene el volumen parejo y solo suaviza el principio y el final.
    """
    muestras = array.array("h")
    total = int(FRECUENCIA * segundos)
    pesos = [1 / n for n in range(1, armonicos + 1)]
    for i in range(total):
        t = i / FRECUENCIA
        valor = sum(peso * math.sin(2 * math.pi * frecuencia * n * t) for n, peso in enumerate(pesos, 1)) / sum(pesos)
        if cuadrada:
            valor = 0.6 if valor > 0 else -0.6
        envolvente = 1 - i / total
        if sostenida:
            envolvente = min(1.0, i / 200, (total - i) / 200)  # 200 muestras: unos 9 ms, para que no truene.
        if pulsos:
            envolvente = 1.0 if int(t * pulsos * 2 / segundos) % 2 == 0 else 0.0
        muestras.append(int(32767 * volumen * valor * envolvente))
    return pygame.mixer.Sound(buffer=muestras.tobytes())


class Sonidos:
    """Efectos sintetizados al arrancar. Si no hay audio disponible, no suenan."""

    def __init__(self, opciones):
        self._opciones = opciones
        self._efectos = {}
        try:
            pygame.mixer.init(FRECUENCIA, -16, 1, 512)
            self._efectos = {
                "zumbido": _onda(155, 0.9, 0.35, cuadrada=True, pulsos=2),
                "golpe": _onda(58, 0.8, 0.9, armonicos=4),
                "tono": _onda(1000, 1.4, 0.16, sostenida=True),
                "tic": _onda(1100, 0.04, 0.25),
                "clic": _onda(520, 0.05, 0.18),
            }
        except pygame.error:
            pass

    def tocar(self, nombre):
        if self._opciones.sonido and nombre in self._efectos:
            self._efectos[nombre].play()
