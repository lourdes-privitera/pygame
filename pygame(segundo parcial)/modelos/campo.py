import pygame
from modelos.coordenada import Coordenada
from constantes import *
from funciones.auxiliares import calcular_centro_horizontal
from funciones.componentes import mostrar_texto_en_contenedor

# Campo
class Campo:
    def __init__(self, texto: str, posicion: Coordenada, fuente: pygame.font.Font = FUENTE_30, campo: pygame.Surface = CAMPO_USUARIO):
        """Inicializa un campo visual que muestra un texto dentro de un contenedor gráfico

        Args:
            texto (str): Texto que se mostrará dentro del campo
            posicion (Coordenada): Posición base del campo respecto al contenedor padre
            fuente (pygame.font.Font, optional): Fuente usada para renderizar el texto
            campo (pygame.Surface, optional): Superficie o imagen plantilla del campo
        """
        self.imagen = campo.copy()
        self.texto = texto
        self.posicion = posicion
        self.rectangulo = None
        mostrar_texto_en_contenedor(self.imagen, self.texto, fuente)

    def obtener_rectangulo(self, contenedor: pygame.Surface, posicion_contenedor: Coordenada = None):
        """Calcula y devuelve el rectángulo del campo dentro del contenedor donde se va a dibuja

        Args:
            contenedor (pygame.Surface): Superficie donde se va a ubicar el campo
            posicion_contenedor (Coordenada, optional): Posición del contenedor padre, si existe

        Returns:
            _type_: Rectángulo que representa el área física del campo en pantalla
        """
        boton_x = calcular_centro_horizontal(contenedor, self.imagen)
        boton_y = self.posicion.y + 50

        if posicion_contenedor:
            boton_x += posicion_contenedor.x
            boton_y += posicion_contenedor.y

        boton_width, boton_height = self.imagen.get_size()
        boton_rect = pygame.Rect(boton_x, boton_y, boton_width, boton_height)

        return boton_rect