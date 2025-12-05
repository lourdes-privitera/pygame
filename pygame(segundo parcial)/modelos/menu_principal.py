import pygame
from modelos.coordenada import Coordenada
from modelos.boton import Boton
from constantes import *
import constantes
from funciones.auxiliares import calcular_centro_horizontal, calcular_centro_vertical

'''
Aca tengo la lógica del menú principal: dibuja el fondo, el título y los botones,
permite navegar entre las distintas ventanas del juego y gestiona los eventos del mouse.
Es la puerta de entrada del jugador y el punto de transición hacia todos los demás módulos.
'''

# Menu Principal
class MenuPrincipal:
    def __init__(self, ventana: pygame.Surface):
        self.ventana = ventana
        self.ventana_actual = VENTANA_MENU_PRINCIPAL
        self.botones = []
        self.posicion = Coordenada(0, 0)
        self.crear_botones()

    def crear_botones(self):
        self.botones.append(Boton('Jugar', Coordenada(VENTANA_CENTRO_WIDTH, 100)))
        self.botones.append(Boton('Rankings', Coordenada(VENTANA_CENTRO_WIDTH, 175)))
        self.botones.append(Boton('Estadisticas', Coordenada(VENTANA_CENTRO_WIDTH, 250)))
        self.botones.append(Boton('Configuracion', Coordenada(VENTANA_CENTRO_WIDTH, 325)))
        self.botones.append(Boton('Customizar', Coordenada(VENTANA_CENTRO_WIDTH, 400)))
        self.botones.append(Boton('Salir', Coordenada(VENTANA_CENTRO_WIDTH, 475)))

    def renderizar(self):
        # Renderizar background
        self.renderizar_background()
        
        # Agregar titulo
        self.renderizar_titulo()

        # Agregar botones
        self.renderizar_botones()

    def renderizar_background(self):
        background = pygame.transform.scale(BACKGROUND, VENTANA_MEDIDA)
        self.ventana.blit(background, (0, 0))

    def renderizar_titulo(self):
        text = FUENTE_30.render(MENU_PRINCIPAL_TITULO, True, MENU_PRINCIPAL_TITULO_COLOR)
        text_sombra = FUENTE_30.render(MENU_PRINCIPAL_TITULO, True, MENU_PRINCIPAL_TITULO_COLOR_SOMBRA)
        self.ventana.blit(text_sombra, (calcular_centro_horizontal(self.ventana, text) + 2, 92))
        self.ventana.blit(text, (calcular_centro_horizontal(self.ventana, text), 90))

    def renderizar_botones(self):
        for boton in self.botones:
            posicion_x = calcular_centro_horizontal(self.ventana, boton.imagen)
            posicion_y = boton.posicion.y + 50
            boton.rectangulo = self.ventana.blit(boton.imagen, (posicion_x, posicion_y))

    def ejecutar(self, cola_eventos: list[pygame.event.Event], ventana_actual: str) -> str:
        self.ventana_actual = ventana_actual

        for evento in cola_eventos:
            if evento.type == pygame.QUIT:
                self.ventana_actual = VENTANA_SALIR
            elif evento.type == pygame.MOUSEMOTION:
                self.manejar_hover_de_botones(evento)
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                self.manejar_evento_click(evento)

        self.renderizar()

        return self.ventana_actual
        
    def manejar_hover_de_botones(self, evento: pygame.event.Event):
        mouse_rect = pygame.Rect(evento.pos, [1,1])

        for boton in self.botones:
            if boton.rectangulo and mouse_rect.colliderect(boton.rectangulo):
                boton.disparar_efecto_hover()
        else:
            boton.remover_efecto_hover()

    def manejar_evento_click(self, evento: pygame.event.Event):
        for boton in self.botones:
            if boton.rectangulo and boton.rectangulo.collidepoint(evento.pos):
                if boton.label == "Jugar":
                    self.ventana_actual = VENTANA_JUGAR
                elif boton.label == "Rankings":
                    self.ventana_actual = VENTANA_RANKING
                elif boton.label == "Estadisticas":
                    self.ventana_actual = VENTANA_ESTADISTICAS
                elif boton.label == "Configuracion":
                    self.ventana_actual = VENTANA_CONFIGURACION
                elif boton.label == "Customizar":
                    self.ventana_actual = VENTANA_CUSTOMIZAR
                elif boton.label == "Salir":
                    self.ventana_actual = VENTANA_SALIR
                elif boton.label == "FACIL":
                    constantes.DIFICULTAD_ACTUAL = "FACIL"
                    return VENTANA_JUGAR
                elif boton.label == "MEDIO":
                    constantes.DIFICULTAD_ACTUAL = "MEDIO"
                    return VENTANA_JUGAR
                elif boton.label == "DIFICIL":
                    constantes.DIFICULTAD_ACTUAL = "DIFICIL"
                    return VENTANA_JUGAR