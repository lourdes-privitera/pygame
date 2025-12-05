import time

#Para representar cada entrada de puntajes en el juego, como si fuera una fila en una tabla de ranking
class Puntaje:
    def __init__(self, puntos: int, fecha: str, nombre: str):
        """Inicializa un objeto Puntaje, que representa un registro de puntaje obtenido en el juego

        Args:
            puntos (int): Cantidad de puntos obtenidos por el jugador
            fecha (str): Fecha en la que se registró el puntaje
            nombre (str): Nombre del jugador asociado a ese puntaje
        """
        self.puntos = puntos
        self.fecha = fecha
        self.nombre = nombre
