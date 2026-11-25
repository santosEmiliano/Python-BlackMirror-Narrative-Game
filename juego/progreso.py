"""Lo que el juego recuerda entre partidas en esta computadora."""

import json
import os
from pathlib import Path

RUTA_PROGRESO = Path(__file__).resolve().parent.parent / "guardado" / "progreso.json"


class Progreso:
    """Partidas terminadas, finales descubiertos y nodos vistos."""

    def __init__(self, ruta=RUTA_PROGRESO):
        self.ruta = Path(ruta)
        datos = self._leer()
        self.partidas_terminadas = datos["partidas_terminadas"]
        self.finales = set(datos["finales"])
        self.nodos = set(datos["nodos"])

    def _leer(self):
        vacio = {"partidas_terminadas": 0, "finales": [], "nodos": []}
        try:
            datos = json.loads(self.ruta.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            return vacio
        return {**vacio, **datos} if isinstance(datos, dict) else vacio

    def guardar(self):
        """Escribe primero a un archivo temporal para no dejar el progreso a medias si algo falla."""
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        datos = {
            "partidas_terminadas": self.partidas_terminadas,
            "finales": sorted(self.finales),
            "nodos": sorted(self.nodos),
        }
        temporal = self.ruta.with_suffix(".tmp")
        temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(temporal, self.ruta)

    def borrar(self):
        self.ruta.unlink(missing_ok=True)
        self.partidas_terminadas = 0
        self.finales.clear()
        self.nodos.clear()
