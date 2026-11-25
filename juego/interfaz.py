"""Lo que el motor necesita de una interfaz. Una ventana gráfica solo tendría que implementar esta clase."""

import time
from abc import ABC, abstractmethod


class Interfaz(ABC):
    def escena(self, nodo, partida):
        """Avisa qué nodo se va a mostrar. Opcional: sirve para cambiar el fondo o lanzar una cinemática."""

    def reloj(self):
        """Segundos con los que el motor mide cuánto tarda el jugador en decidir. Opcional.

        Una ventana con pausa o cinemáticas lo sobrescribe para que ese tiempo no cuente.
        """
        return time.monotonic()

    @abstractmethod
    def encabezado(self, texto):
        """Muestra la hora, el lugar y la fecha de la escena."""

    @abstractmethod
    def parrafos(self, parrafos):
        """Muestra una lista de párrafos."""

    @abstractmethod
    def alerta(self, texto):
        """Muestra un mensaje destacado, como «SUJETO PERDIDO»."""

    @abstractmethod
    def sms(self, texto):
        """Muestra un mensaje entrante de «Número desconocido»."""

    @abstractmethod
    def separador(self):
        """Separa visualmente dos pantallas."""

    @abstractmethod
    def continuar(self):
        """Espera a que el jugador termine de leer."""

    @abstractmethod
    def pregunta(self, texto):
        """Hace una pregunta de sí o no y devuelve un booleano."""

    @abstractmethod
    def pedir_texto(self, indicacion):
        """Pide al jugador que escriba un texto."""

    @abstractmethod
    def elegir(self, opciones, segundos):
        """Devuelve el índice de la opción elegida, o None si se acabaron los segundos.

        Si segundos es None, la decisión no tiene límite de tiempo.
        """
