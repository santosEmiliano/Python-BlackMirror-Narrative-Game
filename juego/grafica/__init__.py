"""Interfaz gráfica del juego."""

from juego.historia import Historia
from juego.motor import Motor
from juego.progreso import Progreso


def ejecutar(con_tiempo=True):
    """Abre la ventana y alterna entre el menú principal y las partidas hasta que el jugador sale."""
    from juego.grafica.interfaz_grafica import InterfazGrafica
    from juego.grafica.menu import Menu
    from juego.grafica.recursos import Opciones
    from juego.grafica.ventana import SalirAlMenu, Ventana

    historia = Historia.cargar()
    opciones = Opciones()
    progreso = Progreso()
    ventana = Ventana(opciones)
    try:
        while Menu(ventana, historia, progreso, opciones).principal() == "jugar":
            interfaz = InterfazGrafica(ventana, opciones)
            motor = Motor(historia, interfaz, progreso, con_tiempo=con_tiempo and opciones.con_tiempo)
            try:
                motor.jugar()
            except SalirAlMenu:
                pass
            progreso.guardar()
    except KeyboardInterrupt:
        pass
    finally:
        progreso.guardar()
        ventana.cerrar()
