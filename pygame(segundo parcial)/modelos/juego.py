import pygame
from constantes import *
from modelos.ventana import Ventana
from modelos.partida import Partida
from modelos.partida_finalizada import PartidaFinalizada
from modelos.menu_principal import MenuPrincipal
from modelos.ranking import Ranking
from modelos.configuracion import Configuracion
from modelos.estadisticas import Estadisticas
from modelos.customizar import Customizar
'''
Desde aca gestiono el funcionamiento central del juego y la navegación entre pantallas.
La clase Juego controla la ventana, la música, los eventos y qué pantalla debe mostrarse en cada momento. Es, básicamente,
el motor que coordina cada parte del proyecto
'''
# Juego
class Juego:
    def __init__(self):
        """Inicializa el motor principal del juego
        """
        self.ventana_actual = VENTANA_MENU_PRINCIPAL
        self.ventana = Ventana().renderizar()
        self.menu_principal = MenuPrincipal(self.ventana)
        self.partida = Partida(self.ventana)
        self.partida_finalizada = PartidaFinalizada(self.ventana)
        self.ranking = Ranking(self.ventana)
        self.configuracion = Configuracion(self.ventana)
        self.estadisticas = Estadisticas(self.ventana)
        self.customizar = Customizar(self.ventana)  # TODO: no está completo
        self.reloj = pygame.time.Clock()
        self.corriendo = True

    def ejecutar_musica(self):
        """Inicia la música de fondo del juego
        """
        pygame.mixer.init()
        pygame.mixer.music.load(MUSICA_JUEGO_PATH)
        pygame.mixer.music.play(-1)

    def ejecutar(self):
        """Ejecuta el bucle principal del juego
        """
        self.ejecutar_musica()

        while self.corriendo:
            cola_eventos = pygame.event.get()

            if self.ventana_actual == VENTANA_MENU_PRINCIPAL:
                nueva_ventana = self.menu_principal.ejecutar(cola_eventos, self.ventana_actual)

                # -----------------------------
                # Si el usuario selecciona JUGAR → crear Partida nueva
                # -----------------------------
                if nueva_ventana == VENTANA_JUGAR:
                    self.partida = Partida(self.ventana)

                self.ventana_actual = nueva_ventana

            elif self.ventana_actual == VENTANA_JUGAR:
                self.ventana_actual = self.partida.jugar(cola_eventos, self.ventana_actual)

            elif self.ventana_actual == VENTANA_PARTIDA_FINALIZADA:
                self.ventana_actual = self.partida_finalizada.mostrar(
                    cola_eventos, self.ventana_actual, self.partida
                )

            elif self.ventana_actual == VENTANA_RANKING:
                self.ventana_actual = self.ranking.mostrar(cola_eventos, self.ventana_actual)

            elif self.ventana_actual == VENTANA_CONFIGURACION:
                nueva = self.configuracion.mostrar(cola_eventos, self.ventana_actual)

                # AGREGADO → si vuelve al menú, recrear partida con nueva dificultad
                if nueva == VENTANA_MENU_PRINCIPAL:
                    self.partida = Partida(self.ventana)

                self.ventana_actual = nueva

            elif self.ventana_actual == VENTANA_ESTADISTICAS:
                self.ventana_actual = self.estadisticas.mostrar(cola_eventos, self.ventana_actual)

            elif self.ventana_actual == VENTANA_CUSTOMIZAR:
                nueva = self.customizar.mostrar(cola_eventos, self.ventana_actual)

                # AGREGADO → si vuelve al menú, recrear partida con nueva dificultad
                if nueva == VENTANA_MENU_PRINCIPAL:
                    self.partida = Partida(self.ventana)

                self.ventana_actual = nueva

            elif self.ventana_actual == VENTANA_SALIR:
                self.corriendo = False

            pygame.display.flip()
            self.reloj.tick(FPS)

        self.finalizar()

    def finalizar(self):
        """Cierra el juego limpiamente
        """
        pygame.quit()
