"""Carga el árbol de decisiones generado por herramientas/arbol.py y evalúa sus condiciones."""

import json
import operator
import re
from pathlib import Path

RUTA_HISTORIA = Path(__file__).resolve().parent.parent / "historia" / "historia.json"

_TERMINO_KARMA = re.compile(r"^k(>=|<=|>|<)([0-9.]+)$")
_OPERADORES = {">=": operator.ge, "<=": operator.le, ">": operator.gt, "<": operator.lt}


class ErrorHistoria(Exception):
    """El árbol de decisiones tiene un problema que impide seguir jugando."""


def cumple(condicion, marcas, karma):
    """Indica si se cumplen todos los términos de una condición, como ['dedo', '!jane', 'k>=3.5']."""
    # Todos los términos tienen que cumplirse (es un AND).
    for termino in condicion:
        comparacion = _TERMINO_KARMA.match(termino)
        if comparacion:
            if not _OPERADORES[comparacion.group(1)](karma, float(comparacion.group(2))):
                return False
        elif termino.startswith("!"):
            if termino[1:] in marcas:
                return False
        elif termino not in marcas:
            return False
    return True


class Historia:
    """Acceso de solo lectura a los capítulos y nodos del juego."""

    def __init__(self, datos):
        self.inicio = datos["inicio"]
        self.regreso_museo = datos["regreso_museo"]
        self.karma_inicial = datos["karma_inicial"]
        self.capitulos = {capitulo["id"]: capitulo for capitulo in datos["capitulos"]}
        self.nodos = {nodo["id"]: nodo for capitulo in datos["capitulos"] for nodo in capitulo["nodos"]}

    @classmethod
    def cargar(cls, ruta=RUTA_HISTORIA):
        try:
            return cls(json.loads(Path(ruta).read_text(encoding="utf-8")))
        except FileNotFoundError:
            raise ErrorHistoria(f"No existe {ruta}. Genéralo con: python herramientas/arbol.py") from None

    def nodo(self, identificador):
        try:
            return self.nodos[identificador]
        except KeyError:
            raise ErrorHistoria(f"El nodo {identificador} no existe.") from None

    def capitulo_de(self, nodo):
        return self.capitulos[nodo["capitulo"]]

    def finales_de(self, capitulo):
        """Títulos de los finales de un capítulo, sin repetir, en el orden del archivo."""
        titulos = (nodo["fin"] for nodo in self.capitulos[capitulo]["nodos"] if nodo["fin"])
        return list(dict.fromkeys(titulos))
