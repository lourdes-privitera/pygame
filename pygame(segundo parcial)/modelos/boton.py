import pygame
from modelos.coordenada import Coordenada
from constantes import *
from funciones.auxiliares import calcular_centro_horizontal, calcular_centro_vertical


class Boton:
    def __init__(self, label: str, posicion: Coordenada, tipo: str = BOTON_TIPO_MENU, icono: pygame.Surface = None):
        """Inicializa el Boton con su imagen, texto, tipo y posición

        Args:
            label (str): Texto que va a mostrar el botón
            posicion (Coordenada): Coordenada vertical donde debe ubicarse el botón
            tipo (str, optional): Define el estilo del botón (MENU,RESPUESTA,VOLUMEN,VOLVER)
            icono (pygame.Surface, optional): Sólo para botones de volumen (imagen que se dibuja dentro del contenedor)
        """
        #Selecciono la imagen según el tipo de botón
        if tipo == BOTON_TIPO_MENU:
            self.imagen = pygame.transform.scale(BOTON_VERDE, (BOTON_ESCALADO_ANCHO, BOTON_ESCALADO_ALTO))
        elif tipo == BOTON_TIPO_RESPUESTA:
            self.imagen = pygame.transform.scale(BOTON_AZUL, (BOTON_ESCALADO_ANCHO + 200, BOTON_ESCALADO_ALTO))
        elif tipo == BOTON_TIPO_VOLUMEN:
            contenedor = pygame.transform.scale(CONTENEDOR_BOTON_VOLUMEN, (75, 75))
            boton_volumen = pygame.transform.scale(icono, (50, 50))
            posicion_x = calcular_centro_horizontal(contenedor, boton_volumen) #Centro icono en contenedor
            posicion_y = calcular_centro_vertical(contenedor, boton_volumen)
            contenedor.blit(boton_volumen, (posicion_x, posicion_y))
            self.imagen = contenedor
        else:
            self.imagen = pygame.transform.scale(BOTON_AZUL, (BOTON_ESCALADO_ANCHO, BOTON_ESCALADO_ALTO))

        self.imagen_original = self.imagen.copy()
        self.label = label
        self.posicion = posicion
        self.rectangulo = None
        self.tipo = tipo
        self.agregar_label()

    def agregar_label(self):
        """Dibuja el texto del botón en su centro
        """
        if self.tipo != BOTON_TIPO_VOLUMEN:
            max_width, max_height = self.imagen.get_size()
            fuente = pygame.font.Font(FUENTE_PATH, 15)
            text = fuente.render(self.label, True, (255, 255, 255))
            #Centro texto en imagen del botón
            self.imagen.blit(text, (max_width // 2 - text.get_width() // 2, max_height // 2 - text.get_height() // 2))

    def disparar_efecto_hover(self):
        """Aplica un efecto visual cuando el mouse pasa por encima del botón
        """
        self.imagen = self.imagen_original.copy()
        brillo = pygame.Surface(self.imagen.get_size(), pygame.SRCALPHA) #Superficie para simular brillo
        brillo.fill((30, 30, 30, 0))
        self.imagen.blit(brillo, (0, 0), special_flags=pygame.BLEND_RGB_ADD) #Mezcla brillo sobre botón
        self.agregar_label() #Redibujo texto

    def remover_efecto_hover(self):
        """Restaura la imagen original del botón sacando el efecto hover
        """
        self.imagen = self.imagen_original.copy()
        self.agregar_label()

    def obtener_rectangulo(self, contenedor: pygame.Surface, posicion_contenedor: Coordenada = None):
        """Calcula y devuelve el rectángulo del botón dentro de un contenedor

        Args:
            contenedor (pygame.Surface): Superficie donde se está dibujando el botón
            posicion_contenedor (Coordenada, optional): Cuando el contenedor está posicionado dentro de otro
        Returns:
            _type_: Área física del botón
        """
        #Calculo posición centrada en contenedor
        boton_x = calcular_centro_horizontal(contenedor, self.imagen)
        boton_y = self.posicion.y + 50
        
        if posicion_contenedor: #Si el contenedor tiene una posición propia ajusta
            boton_x += posicion_contenedor.x
            boton_y += posicion_contenedor.y
            
        #Obtengo tamaño del botón y creo el rectángulo
        boton_width, boton_height = self.imagen.get_size() 
        boton_rect = pygame.Rect(boton_x, boton_y, boton_width, boton_height)

        return boton_rect