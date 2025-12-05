import pygame
from constantes import *
from modelos.boton import Boton
from modelos.campo import Campo
from modelos.coordenada import Coordenada
from funciones.auxiliares import calcular_centro_horizontal
import constantes


# Customizar
class Customizar:
    def __init__(self, ventana: pygame.Surface):
        """Inicializa la pantalla de customización y todos sus elementos visuales

        Args:
            ventana (pygame.Surface): Superficie donde se dibuja toda la interfaz de Customizar
        """

        self.ventana = ventana
        self.ventana_actual = VENTANA_CUSTOMIZAR
        self.boton_volver = Boton('Volver', Coordenada(100, 560), 'CUSTOMIZAR')
        self.boton_guardar = Boton('Guardar', Coordenada(400, 560), 'CUSTOMIZAR')
        self.puntos_ganados = PUNTUACION_ACIERTO
        self.puntos_perdidos = PUNTUACION_ERROR
        self.vidas = CANTIDAD_VIDAS
        self.tiempo = TIEMPO_INICIAL
        self.campo_puntos_ganados = None
        self.campo_puntos_perdidos = None
        self.campo_vidas = None
        self.campo_tiempo = None

        # BOTONES DE DIFICULTAD
        self.boton_facil = Boton("FACIL", Coordenada(VENTANA_CENTRO_WIDTH - 350, 400), 'CUSTOMIZAR')
        self.boton_medio = Boton("MEDIO", Coordenada(VENTANA_CENTRO_WIDTH - 125, 400), 'CUSTOMIZAR')
        self.boton_dificil = Boton("DIFICIL", Coordenada(VENTANA_CENTRO_WIDTH + 100, 400), 'CUSTOMIZAR')

    def renderizar_background(self):
        """Dibuja la imagen de fondo ocupando toda la ventana
        """
        background = pygame.transform.scale(BACKGROUND, VENTANA_MEDIDA)
        self.ventana.blit(background, (0, 0))

    def renderizar_titulo(self):
        """Renderiza el título superior de la pantalla Customizar
        """
        text = FUENTE_30.render(CUSTOMIZAR_TITULO, True, CUSTOMIZAR_TITULO_COLOR)
        text_sombra = FUENTE_30.render(CUSTOMIZAR_TITULO, True, CUSTOMIZAR_TITULO_COLOR_SOMBRA)
        self.ventana.blit(text_sombra, (calcular_centro_horizontal(self.ventana, text) + 2, 42))
        self.ventana.blit(text, (calcular_centro_horizontal(self.ventana, text), 40))

    def renderizar_boton_volver(self):
        """Dibuja el botón “Volver” y actualiza su rectángulo clickable
        """
        self.boton_volver.rectangulo = self.ventana.blit(self.boton_volver.imagen,
                                                         (self.boton_volver.posicion.x, self.boton_volver.posicion.y))

    def renderizar_boton_guardar(self):
        """Dibuja el botón “Guardar” y registra su área de colisión
        """
        self.boton_guardar.rectangulo = self.ventana.blit(self.boton_guardar.imagen,
                                                          (self.boton_guardar.posicion.x, self.boton_guardar.posicion.y))

    def renderizar_campo_puntos_ganados(self):
        """ Renderiza el campo editable de “Puntos ganados
        """
        campo_puntos_ganados_titulo = FUENTE_16.render("Puntos ganados:", False, COLOR_AZUL)
        campo_puntos_ganados_titulo_sombra = FUENTE_16.render("Puntos ganados:", False, COLOR_BLANCO)
        self.ventana.blit(campo_puntos_ganados_titulo_sombra, (22, 100))
        self.ventana.blit(campo_puntos_ganados_titulo, (20, 100))

        campo_puntos_ganados = Campo(str(self.puntos_ganados), 
                                     Coordenada(20, 125), FUENTE_20, CAMPO_CUSTOMIZAR)
        campo_puntos_ganados.rectangulo = self.ventana.blit(campo_puntos_ganados.imagen,
                                                             (campo_puntos_ganados.posicion.x, campo_puntos_ganados.posicion.y))
        self.campo_puntos_ganados = campo_puntos_ganados

    def renderizar_campo_puntos_perdidos(self):
        """Renderiza el campo editable de Puntos perdidos
        """
        campo_puntos_perdidos_titulo = FUENTE_16.render("Puntos perdidos:", False, COLOR_AZUL)
        campo_puntos_perdidos_titulo_sombra = FUENTE_16.render("Puntos perdidos:", False, COLOR_BLANCO)
        self.ventana.blit(campo_puntos_perdidos_titulo_sombra, (522, 100))
        self.ventana.blit(campo_puntos_perdidos_titulo, (520, 100))

        campo_puntos_perdidos = Campo(str(self.puntos_perdidos), 
                                      Coordenada(520, 125), FUENTE_20, CAMPO_CUSTOMIZAR)
        campo_puntos_perdidos.rectangulo = self.ventana.blit(campo_puntos_perdidos.imagen,
                                                              (campo_puntos_perdidos.posicion.x, campo_puntos_perdidos.posicion.y))
        self.campo_puntos_perdidos = campo_puntos_perdidos

    def renderizar_campo_vidas(self):
        """Renderiza el campo editable de Vidas
        """
        campo_vidas_titulo = FUENTE_16.render("Vidas:", False, COLOR_AZUL)
        campo_vidas_titulo_sombra = FUENTE_16.render("Vidas:", False, COLOR_BLANCO)
        self.ventana.blit(campo_vidas_titulo_sombra, (22, 225))
        self.ventana.blit(campo_vidas_titulo, (20, 225))

        campo_vidas = Campo(str(self.vidas), Coordenada(20, 250), FUENTE_20, CAMPO_CUSTOMIZAR)
        campo_vidas.rectangulo = self.ventana.blit(campo_vidas.imagen,
                                                   (campo_vidas.posicion.x, campo_vidas.posicion.y))
        self.campo_vidas = campo_vidas

    def renderizar_campo_tiempo(self):
        """Renderiza el campo editable de Tiempo
        """
        campo_tiempo_titulo = FUENTE_16.render("Tiempo:", False, COLOR_AZUL)
        campo_tiempo_titulo_sombra = FUENTE_16.render("Tiempo:", False, COLOR_BLANCO)
        self.ventana.blit(campo_tiempo_titulo_sombra, (522, 225))
        self.ventana.blit(campo_tiempo_titulo, (520, 225))

        campo_tiempo = Campo(str(self.tiempo), Coordenada(520, 250), FUENTE_16, CAMPO_CUSTOMIZAR)
        campo_tiempo.rectangulo = self.ventana.blit(campo_tiempo.imagen,
                                                     (campo_tiempo.posicion.x, campo_tiempo.posicion.y))
        self.campo_tiempo = campo_tiempo

    def renderizar_campos_de_customizacion(self):
        """ Renderiza todos los campos numéricos de la pantalla
        """
        self.renderizar_campo_puntos_ganados()
        self.renderizar_campo_puntos_perdidos()
        self.renderizar_campo_vidas()
        self.renderizar_campo_tiempo()
    
    def renderizar(self):
        """ Dibuja todos los elementos de la pantalla Customizar
        """
        self.renderizar_background()
        self.renderizar_titulo()
        self.renderizar_campos_de_customizacion()
        self.renderizar_boton_volver()
        self.renderizar_boton_guardar()
        self.renderizar_difucultades()

    def renderizar_difucultades(self):
        """ Renderiza los botones de selección de dificultad (Fácil, Medio, Difícil)
        """
        self.boton_facil.rectangulo = self.ventana.blit(self.boton_facil.imagen,
                                                        (self.boton_facil.posicion.x, self.boton_facil.posicion.y))
        self.boton_medio.rectangulo = self.ventana.blit(self.boton_medio.imagen,
                                                        (self.boton_medio.posicion.x, self.boton_medio.posicion.y))
        self.boton_dificil.rectangulo = self.ventana.blit(self.boton_dificil.imagen,
                                                          (self.boton_dificil.posicion.x, self.boton_dificil.posicion.y))

    def mostrar(self, cola_eventos: list[pygame.event.Event], ventana_actual: str) -> str:
        """Controlador principal de la pantalla Customizar

        Args:
            cola_eventos (list[pygame.event.Event]): Eventos del loop principal
            ventana_actual (str): Pantalla actualmente activa

        Returns:
            str: Próxima ventana a mostrar
        """
        self.ventana_actual = ventana_actual
        self.renderizar()

        for evento in cola_eventos:
            if evento.type == pygame.QUIT:
                self.ventana_actual = VENTANA_SALIR
            elif evento.type == pygame.MOUSEMOTION:
                self.manejar_hover_de_botones(evento)
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                self.manejar_evento_click(evento)

        return self.ventana_actual
    
    def manejar_hover_de_botones(self, evento: pygame.event.Event):
        """Controla el efecto hover de los botones

        Args:
            evento (pygame.event.Event): Evento
        """
        mouse_rect = pygame.Rect(evento.pos, [1,1])

        for boton in [self.boton_volver, self.boton_guardar,
                      self.boton_facil, self.boton_medio, self.boton_dificil]:

            if boton.rectangulo and mouse_rect.colliderect(boton.rectangulo):
                boton.disparar_efecto_hover()
            else:
                boton.remover_efecto_hover()

    def manejar_evento_click(self, evento: pygame.event.Event):
        """Maneja todos los clics de la pantalla Customizar

        Args:
            evento (pygame.event.Event): Eventos
        """

        # --- VOLVER ---
        if self.boton_volver.rectangulo and self.boton_volver.rectangulo.collidepoint(evento.pos):
            self.ventana_actual = VENTANA_MENU_PRINCIPAL
            return

        # --- DIFICULTADES ---
        if self.boton_facil.rectangulo and self.boton_facil.rectangulo.collidepoint(evento.pos):
            constantes.DIFICULTAD_ACTUAL = "FACIL"
            self.ventana_actual = VENTANA_MENU_PRINCIPAL
            return

        if self.boton_medio.rectangulo and self.boton_medio.rectangulo.collidepoint(evento.pos):
            constantes.DIFICULTAD_ACTUAL = "MEDIO"
            self.ventana_actual = VENTANA_MENU_PRINCIPAL
            return

        if self.boton_dificil.rectangulo and self.boton_dificil.rectangulo.collidepoint(evento.pos):
            constantes.DIFICULTAD_ACTUAL = "DIFICIL"
            self.ventana_actual = VENTANA_MENU_PRINCIPAL
            return

        # --- GUARDAR ---
        if self.boton_guardar.rectangulo and self.boton_guardar.rectangulo.collidepoint(evento.pos):
            self.ventana_actual = VENTANA_MENU_PRINCIPAL
            return
