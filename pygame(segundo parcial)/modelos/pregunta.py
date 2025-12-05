from modelos.respuesta import Respuesta

'''
Esta clase representa cada pregunta del juego, valida si la respuesta de jugador es correcta, 
actualiza estadisticas cada vez que aparece la pregunta y permite que el juego analice el desempeño general
'''

class Pregunta:
    def __init__(self, pregunta: str, respuestas: list[Respuesta], respuesta_correcta: int, porcentaje_de_aciertos: int, cantidad_de_fallos: int, cantidad_de_aciertos: int, cantidad_de_veces_preguntada: int):
        """ Inicializa un objeto Pregunta, que representa una pregunta del juego junto con sus estadísticas

        Args:
            pregunta (str): Texto de la pregunta
            respuestas (list[Respuesta]): Lista de objetos Respuesta asociados a esta pregunta
            respuesta_correcta (int): Índice de la respuesta correcta dentro de la lista
            porcentaje_de_aciertos (int): Porcentaje de veces que la pregunta fue respondida correctamente
            cantidad_de_fallos (int): Número total de veces que la pregunta fue respondida incorrectamente
            cantidad_de_aciertos (int): Número total de veces que se respondió bien
            cantidad_de_veces_preguntada (int): Total de veces que esta pregunta apareció
        """
        self.pregunta = pregunta
        self.respuestas = respuestas
        self.respuesta_correcta = int(respuesta_correcta)
        self.porcentaje_de_aciertos = float(porcentaje_de_aciertos)
        self.cantidad_de_fallos = int(cantidad_de_fallos)
        self.cantidad_de_aciertos = int(cantidad_de_aciertos)
        self.cantidad_de_veces_preguntada = int(cantidad_de_veces_preguntada)

    def validar_respuesta(self, respuesta: str) -> bool:
        """Compara la respuesta ingresada por el usuario con la respuesta correcta

        Args:
            respuesta (str): Texto ingresado por el usuario

        Returns:
            bool: True si la respuesta es correcta o False si es incorrecta
        """
        respuesta_correcta_texto = self.respuestas[self.respuesta_correcta - 1].respuesta
        return respuesta.upper() == respuesta_correcta_texto.upper()
    
    def recalcular_contadores(self, es_acierto: bool):
        """Actualiza las estadísticas de la pregunta después de ser respondida

        Args:
            es_acierto (bool): True si la respuesta del jugador fue correcta, False si fue incorrecta
        """
        self.cantidad_de_veces_preguntada += 1
        if es_acierto:
            self.cantidad_de_aciertos += 1
        else:
            self.cantidad_de_fallos += 1
        self.porcentaje_de_aciertos = (self.cantidad_de_aciertos / self.cantidad_de_veces_preguntada) * 100
