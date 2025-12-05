# Respuesta
class Respuesta:
    def __init__(self, respuesta: str, esconder: bool = False):
        """Inicializa un objeto Respuesta, que representa una posible respuesta dentro del juego

        Args:
            respuesta (str): El texto de la respuesta
            esconder (bool, optional): Indica si la respuesta debe mostrarse oculta (False x defecto)
        """
        self.respuesta = respuesta
        self.esconder = esconder