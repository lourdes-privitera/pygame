import pygame
from constantes import *
from modelos.boton import Boton
from modelos.coordenada import Coordenada

"""
Encargado de crear componentes visuales reutilizables para la interfaz:
botones del menú y renderizado adaptable de textos dentro de contenedores.
"""

# Botones
def crear_lista_botones(ventana: pygame.Surface) -> list[Boton]:
    """Crea y devuelve la lista de botones principales del menú, ubicados de manera centrada dentro de la ventana del juego

    Args:
        ventana (pygame.Surface): Ventana del juego (Para calcular el ancho total y posicionar los botones centrados horizontalmente)

    Returns:
        list[Boton]:  Una lista con los botones del menú principal, ya instanciados y con su posición definida
    """
    lista_botones = []

    mitad_width_ventana = ventana.get_width() // 2

    lista_botones.append(Boton('Jugar', Coordenada(mitad_width_ventana, 100)))
    lista_botones.append(Boton('Configuracion', Coordenada(mitad_width_ventana, 200)))
    lista_botones.append(Boton('Salir', Coordenada(mitad_width_ventana, 300)))

    return lista_botones

def mostrar_texto_en_contenedor(contenedor: pygame.Surface, texto: str, fuente: pygame.font.Font = FUENTE_20):
    """ Dibuja un texto dentro de un contenedor (Surface) ajustándolo al ancho disponible y centrando tanto las líneas como el bloque completo de texto

    Args:
        contenedor (pygame.Surface): Superficie donde se dibujará el texto (rectángulo)
        texto (str): Texto completo que se quiere mostrar
        fuente (pygame.font.Font, optional): Fuente usada para renderizar (por defecto FUENTE_20)
    """
    #Dividir el texto en palabras
    palabras = texto.split()
    lineas = []
    linea_actual = []
    ancho_contenedor = contenedor.get_width() - 80
        
    #Crear líneas que se ajusten al ancho
    for palabra in palabras:
        linea_prueba = ' '.join(linea_actual + [palabra])
        ancho_texto = fuente.size(linea_prueba)[0]

        if ancho_texto <= ancho_contenedor:
            linea_actual.append(palabra)
        else:
            lineas.append(' '.join(linea_actual))
            linea_actual = [palabra]
        
    if linea_actual:
        lineas.append(' '.join(linea_actual))
        
    #Calcular altura total del texto
    altura_linea = fuente.get_height()
    altura_total = len(lineas) * altura_linea
    
    #Posición inicial Y centrada
    y_inicial = (contenedor.get_height() - altura_total) // 2
    
    #Renderizar cada línea centrada
    for i in range(len(lineas)): #Lista de texto 
        superficie_texto = fuente.render(lineas[i], True, COLOR_AZUL) #Crea una imagen del texto 
        x_centrado = (contenedor.get_width() - superficie_texto.get_width()) // 2 #Dividir -  /2 lo centra
        y_pos = y_inicial + (i * altura_linea) #Linea actual y_inicial inicio
        contenedor.blit(superficie_texto, (x_centrado, y_pos)) #Dibuja texto 