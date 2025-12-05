import pygame
import time
 
#PARA CENTRAR EL ELEMENTO DENTRO DEL CONTENEDOR PJ BOTONES TEXTO
def calcular_centro_horizontal(contenedor: pygame.Surface, elemento: pygame.Surface) -> int:
    """Calcula la posición X necesaria para centrar horizontalmente un elemento dentro de un contenedor

    Args:
        contenedor (pygame.Surface): Superficie donde se mostrará el elemento
        elemento (pygame.Surface):  Superficie que se quiere centrar horizontalmente

    Returns:
        int: La coordenada X exacta donde el elemento quedará centrado
    """
    return contenedor.get_width() // 2 - elemento.get_width() // 2

def calcular_centro_vertical(contenedor: pygame.Surface, elemento: pygame.Surface) -> int:
    """Calcula la posición Y necesaria para centrar verticalmente un elemento dentro de un contenedor

    Args:
        contenedor (pygame.Surface): Superficie que actúa como base (ventana/panel)
        elemento (pygame.Surface):  Elemento que se quiere centrar verticalmente

    Returns:
        int: Coordenada Y donde queda centrado
    """
    return contenedor.get_height() // 2 - elemento.get_height() // 2

def obtener_fecha():
    """Devuelve la fecha actual del sistema en formato legible (DD/MM/YY)

    Returns:
        _type_: Cadena con la fecha (DD/MM/YY)
    """
    timestamp = time.time()
    tiempo_local = time.localtime(timestamp)
    fecha_legible = time.strftime("%d/%m/%Y", tiempo_local)
    return fecha_legible

def reproducir_sonido(sonido):
    """Reproduce un sonido utilizando pygame

    Args:
        sonido (_type_): El objeto de sonido ya cargado que se quiere reproducir
    """
    sonido.play()
 