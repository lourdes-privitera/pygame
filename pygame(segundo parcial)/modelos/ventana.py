import pygame
from constantes import VENTANA_MEDIDA

# Ventana
class Ventana:
    def __init__(self):
        """Inicializa un objeto Ventana configurando su título por defecto
        """
        self.caption = 'PREGUNTADOS'

    def renderizar(self) -> pygame.Surface:
        """Crea y muestra la ventana principal del juego utilizando pygame

        Returns:
            pygame.Surface: Superficie (pantalla) sobre la cual se dibuja todo el juego
        """
        pygame.display.set_caption(self.caption) #Aplico título a la ventana
        ventana = pygame.display.set_mode(VENTANA_MEDIDA) #Crea la ventana con el tamaño definido en constantes

        return ventana
