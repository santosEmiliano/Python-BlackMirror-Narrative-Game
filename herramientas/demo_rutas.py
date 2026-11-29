"""Juega tres partidas completas solas, cada una con un estilo distinto, y compara a dónde llegó cada una.

Uso:
    python herramientas/demo_rutas.py

Sirve para demostrar que las decisiones cambian la historia sin tener que jugar horas.
No toca el progreso guardado: usa un archivo temporal.
"""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from juego.historia import Historia, cumple  # noqa: E402
from juego.interfaz import Interfaz  # noqa: E402
from juego.motor import Motor  # noqa: E402
from juego.progreso import Progreso  # noqa: E402

HISTORIA = Historia.cargar()


class InterfazAutomatica(Interfaz):
    """No dibuja nada: elige con una estrategia y anota los nodos por los que pasa."""

    def __init__(self, estrategia):
        self.estrategia = estrategia
        self.motor = None
        self.nodos = []
        self.usadas = {}  # nodo -> opciones ya elegidas ahí, para no repetir una que llevó a un fallo

    def escena(self, nodo, partida):
        self.nodos.append(nodo["id"])

    def encabezado(self, texto): pass
    def parrafos(self, parrafos): pass
    def alerta(self, texto): pass
    def sms(self, texto): pass
    def separador(self): pass
    def continuar(self): pass

    def pregunta(self, texto):
        return False

    def pedir_texto(self, indicacion):
        return "callate y baila" if indicacion == "Las tres palabras" else "Demo"

    def elegir(self, opciones, segundos):
        # El motor solo manda los textos; aquí se buscan las opciones completas para ver su karma.
        partida = self.motor.partida
        nodo = HISTORIA.nodo(partida.nodo)
        visibles = [o for o in nodo["opciones"] if cumple(o["condicion"], partida.marcas, partida.karma)]
        usadas = self.usadas.setdefault(nodo["id"], set())
        # Sin esto, al volver de un fallo la estrategia elegiría lo mismo y el juego nunca acabaría.
        candidatas = [o for o in visibles if o["texto"] not in usadas and not o["reintento"]] or visibles
        elegida = candidatas[self.estrategia(candidatas)]
        usadas.add(elegida["texto"])
        return visibles.index(elegida)


def serie(opciones):
    """Lo que pasó en el episodio (la opción canon). Si no hay, la primera."""
    return next((i for i, o in enumerate(opciones) if o["canon"]), 0)


def amable(opciones):
    """Siempre la opción que más karma da."""
    return max(range(len(opciones)), key=lambda i: opciones[i]["karma"])


def cruel(opciones):
    """Siempre la opción que más karma quita."""
    return min(range(len(opciones)), key=lambda i: opciones[i]["karma"])


def jugar(nombre, estrategia):
    with tempfile.TemporaryDirectory() as carpeta:
        interfaz = InterfazAutomatica(estrategia)
        motor = Motor(HISTORIA, interfaz, Progreso(Path(carpeta) / "progreso.json"), con_tiempo=False)
        interfaz.motor = motor
        final = motor.jugar()
    partida = motor.partida
    return {
        "nombre": nombre,
        "final": final,
        "karma": partida.karma,
        "decisiones": len(partida.decisiones),
        "nodos": len(interfaz.nodos),
        "capitulos": [(f.capitulo, f.titulo) for f in partida.fines],
        "perdidos": len(partida.perdidos),
        "recorrido": set(interfaz.nodos),
    }


def main():
    partidas = [jugar("Seguir la serie", serie), jugar("Siempre amable", amable), jugar("Siempre cruel", cruel)]
    for p in partidas:
        print(f"\n=== {p['nombre'].upper()} ===")
        print(f"Decisiones tomadas: {p['decisiones']}   Nodos recorridos: {p['nodos']}   Sujetos perdidos: {p['perdidos']}")
        for capitulo, titulo in p["capitulos"]:
            print(f"  Final de {HISTORIA.capitulos[capitulo]['titulo']:<20} {titulo}")
        print(f"  Karma al llegar a la sala final: {p['karma']:.2f} de 5")
        print(f"  FINAL DEL JUEGO: {p['final']}")

    print("\n=== NODOS EN COMÚN ===")
    for i, a in enumerate(partidas):
        for b in partidas[i + 1:]:
            comunes = len(a["recorrido"] & b["recorrido"])
            print(f"  {a['nombre']} vs {b['nombre']}: {comunes} nodos compartidos de "
                  f"{len(a['recorrido'])} y {len(b['recorrido'])}")


if __name__ == "__main__":
    main()
