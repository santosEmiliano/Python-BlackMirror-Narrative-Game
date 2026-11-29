"""Interfaz de terminal, con cuenta regresiva real en Windows, macOS y Linux."""

import math
import os
import shutil
import sys
import textwrap
import time

from juego.interfaz import Interfaz

ANCHO_MAXIMO = 88
PAUSA_DE_LECTURA = 0.05
TECLA_CTRL_C = "\x03"
TECLAS_ENTER = ("\r", "\n")
TECLAS_BORRAR = ("\b", "\x7f")
PREFIJOS_TECLA_ESPECIAL = ("\x00", "\xe0")


class TecladoWindows:
    """Lee teclas sin esperar a que el jugador presione Enter."""

    def __enter__(self):
        import msvcrt
        self._msvcrt = msvcrt
        return self

    def __exit__(self, *_):
        return False

    def hay_tecla(self):
        return self._msvcrt.kbhit()

    def leer(self):
        tecla = self._msvcrt.getwch()
        if tecla in PREFIJOS_TECLA_ESPECIAL:
            self._msvcrt.getwch()
            return ""
        return tecla


class TecladoPosix:
    """Pone la terminal en modo de una tecla a la vez y la restaura al salir."""

    def __enter__(self):
        import select
        import termios
        import tty
        self._select = select
        self._termios = termios
        self._descriptor = sys.stdin.fileno()
        self._configuracion = termios.tcgetattr(self._descriptor)
        tty.setcbreak(self._descriptor)
        return self

    def __exit__(self, *_):
        self._termios.tcsetattr(self._descriptor, self._termios.TCSADRAIN, self._configuracion)
        return False

    def hay_tecla(self):
        return bool(self._select.select([sys.stdin], [], [], 0)[0])

    def leer(self):
        return os.read(self._descriptor, 1).decode(errors="ignore")


def crear_teclado():
    return TecladoWindows() if os.name == "nt" else TecladoPosix()


class InterfazTerminal(Interfaz):
    """La versión del juego que corre en la consola, sin pygame."""

    def __init__(self, entrada=None, salida=None, teclado=crear_teclado):
        self._entrada = entrada or sys.stdin
        self._salida = salida or sys.stdout
        self._crear_teclado = teclado
        self._con_color = self._salida.isatty() and "NO_COLOR" not in os.environ
        if hasattr(self._salida, "reconfigure"):
            self._salida.reconfigure(encoding="utf-8")
        if self._con_color and os.name == "nt":
            os.system("")  # Activa las secuencias de color en la consola de Windows.

    # ----------------------------------------------------------------------- salida

    def _escribir(self, texto="", fin="\n"):
        self._salida.write(texto + fin)
        self._salida.flush()

    def _color(self, texto, codigo):
        return f"\033[{codigo}m{texto}\033[0m" if self._con_color else texto

    def _ajustar_linea(self, linea):
        if not linea.strip():
            return ""
        ancho = min(shutil.get_terminal_size((ANCHO_MAXIMO, 24)).columns - 2, ANCHO_MAXIMO)
        contenido = linea.lstrip()
        sangria = " " * (len(linea) - len(contenido))
        vineta = contenido.split(" ", 1)[0]
        colgante = " " * (len(vineta) + 1) if vineta == "·" or vineta.rstrip(".").isdigit() else ""
        return textwrap.fill(contenido, ancho, initial_indent=sangria, subsequent_indent=sangria + colgante)

    def _ajustar(self, parrafo):
        return "\n".join(self._ajustar_linea(linea) for linea in parrafo.split("\n"))

    def encabezado(self, texto):
        self._escribir()
        self._escribir(self._color(texto.upper(), "2"))
        self._escribir()

    def parrafos(self, parrafos):
        self._escribir("\n\n".join(self._ajustar(parrafo) for parrafo in parrafos))

    def alerta(self, texto):
        self._escribir()
        self._escribir(self._color(texto, "1;31"))

    def sms(self, texto):
        self._escribir(self._color(f"  [Número desconocido] {texto}", "36"))

    def separador(self):
        self._escribir()
        self._escribir("─" * 40)

    # ----------------------------------------------------------------------- entrada

    def _leer_linea(self, indicacion):
        self._escribir(indicacion, fin="")
        linea = self._entrada.readline()
        if not linea:
            raise EOFError
        return linea.strip()

    def continuar(self):
        self._leer_linea(self._color("[Enter para continuar] ", "2"))

    def pregunta(self, texto):
        while True:
            respuesta = self._leer_linea(f"{texto} (s/n) ").casefold()
            if respuesta in ("s", "si", "sí"):
                return True
            if respuesta in ("n", "no", ""):
                return False

    def pedir_texto(self, indicacion):
        return self._leer_linea(f"{indicacion}: ")

    def elegir(self, opciones, segundos):
        self._escribir()
        for numero, opcion in enumerate(opciones, 1):
            self._escribir(self._ajustar(f"  {numero}. {opcion}"))
        if segundos is None or not self._entrada.isatty():
            return self._elegir_sin_tiempo(opciones)
        return self._elegir_con_tiempo(opciones, segundos)

    def _indice_valido(self, respuesta, opciones):
        # Solo acepta un número dentro del rango; letras, vacío o fuera de rango dan None.
        if respuesta.isdigit() and 1 <= int(respuesta) <= len(opciones):
            return int(respuesta) - 1
        return None

    def _elegir_sin_tiempo(self, opciones):
        while True:
            indice = self._indice_valido(self._leer_linea("> "), opciones)
            if indice is not None:
                return indice
            self._escribir(self._color(f"Opción no válida. Escribe un número del 1 al {len(opciones)}.", "2"))

    def _elegir_con_tiempo(self, opciones, segundos):
        # Lee tecla por tecla para poder mostrar la cuenta regresiva mientras el jugador escribe.
        limite = time.monotonic() + segundos
        escrito, mostrado = "", None
        with self._crear_teclado() as teclado:
            while True:
                restante = limite - time.monotonic()
                if restante <= 0:
                    self._escribir()
                    return None
                actual = (math.ceil(restante), escrito)
                if actual != mostrado:
                    self._escribir(f"\r[{actual[0]:>2} s] > {escrito} \b", fin="")
                    mostrado = actual
                if not teclado.hay_tecla():
                    time.sleep(PAUSA_DE_LECTURA)
                    continue
                tecla = teclado.leer()
                if tecla == TECLA_CTRL_C:
                    raise KeyboardInterrupt
                if tecla in TECLAS_ENTER:
                    indice = self._indice_valido(escrito, opciones)
                    if indice is not None:
                        self._escribir()
                        return indice
                    escrito = ""
                elif tecla in TECLAS_BORRAR:
                    escrito = escrito[:-1]
                elif tecla.isdigit():
                    escrito += tecla
