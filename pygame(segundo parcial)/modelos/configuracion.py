import pygame
import constantes
from funciones.auxiliares import calcular_centro_horizontal, calcular_centro_vertical
from modelos.boton import Boton
from modelos.coordenada import Coordenada
'''
Desde aca manejo la ventana donde el jugador ajusta el volumen del juego.
Renderiza botones, una barra visual del nivel de sonido y detecta clicks y hover.
Controla también cuándo volver al menú principal
'''
# Configuracion
class Configuracion:
    def __init__(self, ventana: pygame.Surface):
        """Inicializa los elementos de la ventana de configuración

        Args:
            ventana (pygame.Surface): Superficie principal del juego
        """
        self.ventana = ventana
        self.ventana_actual = constantes.VENTANA_CONFIGURACION

        self.boton_volver = Boton('Volver', Coordenada(0, 720), 'CONFIGURACION')

        self.botones_de_volumen: list[Boton] = []
        self.volumen_actual = 100

        #pygame.mixer.music.set_volume(0)  # SOLO PRUEBAS

        self.crear_botones_de_volumen()

    # -------------------------------
    # RENDERIZADO
    # -------------------------------

    def renderizar_background(self):
        """Dibuja el fondo de la ventana de configuración
        """
        background = pygame.transform.scale(constantes.BACKGROUND, constantes.VENTANA_MEDIDA)
        self.ventana.blit(background, (0, 0))

    def renderizar_titulo(self):
        """ Renderiza el título CONFIGURACIÓN en la parte superior de la pantalla
        """
        text = constantes.FUENTE_30.render(constantes.CONFIGURACION_TITULO, True, constantes.CONFIGURACION_TITULO_COLOR)
        text_sombra = constantes.FUENTE_30.render(constantes.CONFIGURACION_TITULO, True, constantes.CONFIGURACION_TITULO_COLOR_SOMBRA)

        x = calcular_centro_horizontal(self.ventana, text)
        self.ventana.blit(text_sombra, (x + 2, 42))
        self.ventana.blit(text, (x, 40))

    def crear_botones_de_volumen(self):
        """Crea los botones que controlan el volumen (más, menos, mutear, desmutear)
        """
        self.botones_de_volumen = []

        boton_volumen_menos = Boton("MENO", Coordenada(100, 100), constantes.BOTON_TIPO_VOLUMEN, constantes.BOTON_VOLUMEN_MENOS)
        boton_volumen_mas = Boton("MAS", Coordenada(600, 100), constantes.BOTON_TIPO_VOLUMEN, constantes.BOTON_VOLUMEN_MAS)
        boton_volumen_mutear = Boton("MUTEAR", Coordenada(100, 200), constantes.BOTON_TIPO_VOLUMEN, constantes.BOTON_VOLUMEN_MUTEAR)
        boton_volumen_desmutear = Boton("DESMUTEAR", Coordenada(600, 200), constantes.BOTON_TIPO_VOLUMEN, constantes.BOTON_VOLUMEN_DESMUTEAR)

        self.botones_de_volumen.extend([
            boton_volumen_menos,
            boton_volumen_mas,
            boton_volumen_mutear,
            boton_volumen_desmutear
        ])

    def renderizar_control_volumen(self):
        """ Dibuja los botones de control de volumen en pantalla
        """
        for boton in self.botones_de_volumen:
            boton.rectangulo = self.ventana.blit(boton.imagen, (boton.posicion.x, boton.posicion.y))

    def renderizar_barra_volumen(self):
        """Renderiza la barra gráfica que representa el volumen actual
        """
        barra_base = pygame.Surface((300, 30))
        barra_base.fill((100, 100, 100))

        ancho_nivel = int(300 * self.volumen_actual / 100)
        barra_nivel = pygame.Surface((ancho_nivel, 30))
        barra_nivel.fill((64, 174, 120))

        pos_x = calcular_centro_horizontal(self.ventana, barra_base)

        self.ventana.blit(barra_base, (pos_x, 120))
        self.ventana.blit(barra_nivel, (pos_x, 120))

        pygame.draw.rect(self.ventana, constantes.COLOR_NEGRO, (pos_x, 120, 300, 30), 2)

        texto = constantes.FUENTE_20.render(f"{self.volumen_actual}%", True, constantes.COLOR_BLANCO)
        self.ventana.blit(texto, (calcular_centro_horizontal(self.ventana, texto), 125))

    def renderizar_boton_volver(self):
        """Dibuja el botón "Volver" centrado en la parte inferior de la pantalla
        """
        pos_x = calcular_centro_horizontal(self.ventana, self.boton_volver.imagen)
        self.boton_volver.rectangulo = self.ventana.blit(self.boton_volver.imagen, (pos_x, self.boton_volver.posicion.y))
 
    def renderizar(self):
        """Renderiza todos los elementos gráficos de la ventana
        """
        self.renderizar_background()
        self.renderizar_titulo()
        self.renderizar_control_volumen()
        self.renderizar_barra_volumen()
        self.renderizar_boton_volver()

    # -------------------------------
    # EVENTOS
    # -------------------------------

    def mostrar(self, cola_eventos: list[pygame.event.Event], ventana_actual: str) -> str:
        """ Controla la lógica principal de la ventana de configuración

        Args:
            cola_eventos (list[pygame.event.Event]): Lista de eventos capturados por pygame
            ventana_actual (str): Identificador de la ventana actual

        Returns:
            str: La ventana que debe mostrarse a continuación
        """
        self.ventana_actual = ventana_actual

        for evento in cola_eventos:
            if evento.type == pygame.QUIT:
                self.ventana_actual = constantes.VENTANA_SALIR
            elif evento.type == pygame.MOUSEMOTION:
                self.manejar_hover_de_botones(evento)
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                self.manejar_evento_click(evento)

        self.renderizar()
        return self.ventana_actual

    def manejar_hover_de_botones(self, evento: pygame.event.Event):
        """Detecta si el mouse pasa por encima de un botón y activa el efecto hover

        Args:
            evento (pygame.event.Event): Evento MOUSEMOTION con la posición actual del cursor
        """
        mouse_rect = pygame.Rect(evento.pos, (1, 1))

        # Hover Volver
        if self.boton_volver.rectangulo:
            if mouse_rect.colliderect(self.boton_volver.rectangulo):
                self.boton_volver.disparar_efecto_hover()
            else:
                self.boton_volver.remover_efecto_hover()

        # Hover Botones de volumen
        for boton in self.botones_de_volumen:
            if boton.rectangulo:
                if mouse_rect.colliderect(boton.rectangulo):
                    boton.disparar_efecto_hover()
                else:
                    boton.remover_efecto_hover()

    def manejar_evento_click(self, evento: pygame.event.Event):
        """ Procesa los clicks en los botones de la ventana de configuración

        Args:
            evento (pygame.event.Event): Evento MOUSEBUTTONDOWN con la posición del click
        """
        # Click VOLVER
        if self.boton_volver.rectangulo and self.boton_volver.rectangulo.collidepoint(evento.pos):
            self.ventana_actual = constantes.VENTANA_MENU_PRINCIPAL
            return

        # Click en los botones de volumen
        for boton in self.botones_de_volumen:
            if boton.rectangulo and boton.rectangulo.collidepoint(evento.pos):
                if boton.label == "MUTEAR":
                    pygame.mixer.music.pause()
                elif boton.label == "DESMUTEAR":
                    pygame.mixer.music.unpause()
                elif boton.label == "MENO":
                    self.setear_volumen(self.volumen_actual - 10)
                elif boton.label == "MAS":
                    self.setear_volumen(self.volumen_actual + 10)

    # -------------------------------
    # LÓGICA
    # -------------------------------

    def setear_volumen(self, volumen: int):
        """Ajusta el volumen de la música del juego dentro del rango permitido

        Args:
            volumen (int): Nuevo nivel de volumen solicitado
        """
        if volumen < 0:
            volumen = 0
        if volumen > 100:
            volumen = 100

        self.volumen_actual = volumen
        pygame.mixer.music.set_volume(volumen / 100)
