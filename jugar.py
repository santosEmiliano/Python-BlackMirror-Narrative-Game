"""Inicia el juego en la terminal.

Uso:
    python jugar.py                   partida normal
    python jugar.py --sin-tiempo      sin cuentas regresivas
    python jugar.py --borrar-progreso olvida finales descubiertos y partidas terminadas
"""

import argparse
import sys

from juego.historia import ErrorHistoria, Historia
from juego.motor import Motor
from juego.progreso import Progreso
from juego.terminal import InterfazTerminal


def main():
    parser = argparse.ArgumentParser(description="Black Museum, un juego de decisiones.")
    parser.add_argument("--sin-tiempo", action="store_true", help="quita las cuentas regresivas")
    parser.add_argument("--borrar-progreso", action="store_true", help="olvida lo descubierto y sale")
    argumentos = parser.parse_args()

    progreso = Progreso()
    if argumentos.borrar_progreso:
        progreso.borrar()
        print("Progreso borrado.")
        return 0

    interfaz = InterfazTerminal()
    try:
        motor = Motor(Historia.cargar(), interfaz, progreso, con_tiempo=not argumentos.sin_tiempo)
        motor.jugar()
    except (KeyboardInterrupt, EOFError):
        progreso.guardar()
        print("\nTe quitas los audífonos. La audioguía sigue encendida.")
    except ErrorHistoria as error:
        print(f"\nNo se puede continuar: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
