"""Estado de una partida en curso."""

from __future__ import annotations

from dataclasses import dataclass, field

KARMA_MINIMO = 0.0
KARMA_MAXIMO = 5.0
KARMA_BAJO = 1.4


@dataclass
class Decision:
    """Una opción elegida por el jugador."""

    capitulo: str
    nodo: str
    hora: str | None
    sujeto: str
    texto: str
    orden: str | None
    peso: str | None
    consecuencia: str | None
    canon: bool
    segundos: float
    por_tiempo: bool = False
    revertida: bool = False


@dataclass
class FinDeCapitulo:
    """Cómo terminó un capítulo, para la sala final y las noticias."""

    capitulo: str
    titulo: str
    titular: str | None
    hora: str | None


@dataclass
class Foto:
    """Lo que se restaura al volver a un punto de control."""

    marcas: set
    karma: float
    decisiones: int


@dataclass
class Partida:
    """Todo lo que el jugador lleva acumulado en la partida actual."""

    nodo: str
    karma: float
    nombre: str = ""
    invitado: str = ""
    marcas: set = field(default_factory=set)       # Decisiones previas que la historia revisa después.
    decisiones: list = field(default_factory=list)
    perdidos: list = field(default_factory=list)
    fines: list = field(default_factory=list)
    fotos: dict = field(default_factory=dict)      # Puntos de control para reintentar.

    def sumar_karma(self, cambio):
        # El karma siempre se queda entre 0 y 5.
        self.karma = max(KARMA_MINIMO, min(KARMA_MAXIMO, self.karma + cambio))

    def guardar_foto(self, nodo):
        self.fotos[nodo] = Foto(set(self.marcas), self.karma, len(self.decisiones))

    def restaurar_foto(self, nodo):
        """Vuelve al punto de control. Lo decidido desde entonces queda en el registro como revertido."""
        foto = self.fotos.get(nodo)
        if foto is None:
            return
        self.marcas = set(foto.marcas)
        self.karma = foto.karma
        for decision in self.decisiones[foto.decisiones:]:
            decision.revertida = True

    def registrar_perdido(self, costo):
        if costo and costo not in self.perdidos:
            self.perdidos.append(costo)

    def decisiones_de(self, capitulo):
        return [decision for decision in self.decisiones if decision.capitulo == capitulo]
