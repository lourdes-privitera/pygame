import os
import json
from modelos.pregunta import Pregunta
from modelos.respuesta import Respuesta
from modelos.puntaje import Puntaje
from constantes import PREGUNTAS_CSV_PATH, RANKING_JSON_PATH

'''
Este archivo se encarga de cargar y guardar información persistente del juego. 
leer_csv_preguntas() carga las preguntas desde el archivo CSV apenas inicia el juego. actualizar_csv_de_preguntas() guarda las estadísticas de cada pregunta a medida que voy jugando. leer_json_ranking() se usa cuando quiero mostrar el Top 10. 
generar_json() se utiliza al finalizar la partida para guardar el puntaje, el nombre del jugador y la fecha en el archivo ranking.json. 
Las funciones auxiliares como crear_dato_csv y crear_pregunta_en_csv me permiten convertir los datos a líneas de texto para poder escribirlas correctamente en los archivos.

'''
def leer_csv_preguntas() -> list[Pregunta]:
    """Lee el archivo preguntas.csv de forma algorítmica

    Returns:
        list[Pregunta]: Una lista de objetos Pregunta listos para usar. Si el archivo no existe, retorna False
    """
    lista_preguntas = []
    
    if os.path.exists(PREGUNTAS_CSV_PATH): #Verifico que existe
        with open(PREGUNTAS_CSV_PATH, "r", encoding="latin-1") as archivo:


            for linea in archivo:
                linea_aux = linea.replace("\n","")
                lista_valores = linea_aux.split(",") #Separo toda la línea por comas (genera lista)
                pregunta = lista_valores[0] #Defino al primer valor como el texto de la pregunta
                lista_respuestas = []
                for respuesta in lista_valores[1:5]: #Las siguientes 4 posiciones son las posibles respuestas
                    lista_respuestas.append(Respuesta(respuesta))
                respuesta_correcta = lista_valores[5]
                porcentaje_de_aciertos = lista_valores[6]
                cantidad_de_fallos = lista_valores[7]
                cantidad_de_aciertos = lista_valores[8]
                cantidad_de_veces_preguntada = lista_valores[9]
                nueva_pregunta = Pregunta(pregunta, lista_respuestas, respuesta_correcta, porcentaje_de_aciertos, cantidad_de_fallos, cantidad_de_aciertos, cantidad_de_veces_preguntada)
                lista_preguntas.append(nueva_pregunta)
    else:
        return False
    
    return lista_preguntas

def leer_json_ranking() -> list[Puntaje]:
    """Lee el archivo ranking.json y devuelve una lista de objetos Puntaje

    Returns:
        list[Puntaje]: Una lista de objetos Puntaje totalmente preparados para ser usados en el ranking
    """
    lista_ranking = []
    if os.path.exists(RANKING_JSON_PATH):
        with open(RANKING_JSON_PATH,"r") as archivo: #Abro el archivo .json en modo lectura
            listado = json.load(archivo) #Cargo el contenido como una lista de diccionarios
            for puntaje in listado:
                puntaje_aux = Puntaje(puntaje["puntos"], puntaje["fecha"], puntaje["nombre"]) #DEFINO DICCIONARIO
                lista_ranking.append(puntaje_aux)  #AgregO el Puntaje a la lista final
        return lista_ranking
    else:  #Si el archivo no existe, devuelvo lista vacía

        return []
    
def crear_dato_csv(diccionario:dict, separador:str) -> str:
    """Convierte un diccionario en una línea de texto con formato CSV, uniendo todos sus valores usando el separador

    Args:
        diccionario (dict): Diccionario del cual se tomarán los valores (orden final depende del orden interno)
        separador (str): Caracter usado para unir los valores

    Returns:
        str: Cadena de texto con todos los valores del diccionario colocados en una sola línea, separados por separador
    """
    lista_valores = list(diccionario.values()) #Obtengo todos los valores del diccionario como lista
    for i in range(len(lista_valores)):
        lista_valores[i] = str(lista_valores[i])  #Convierto a string
    linea = separador.join(lista_valores)  #Uno todos los valores con el separador

    return linea

def guardar_csv(nombre_archivo:str, lista:list) -> bool:
    """Guarda en un archivo CSV todos los diccionarios contenidos en una lista

    Args:
        nombre_archivo (str): Ruta del archivo donde se guardará el CSV (preguntas.csv)
        lista (list): Lista de diccionarios, donde cada diccionario representa una fila del CSV

    Returns:
        bool: True si el archivo se guardó correctamente o False si la lista está vacía o no es una lista
    """
    if type(lista) == list and len(lista) > 0:
        with open(nombre_archivo,"w") as archivo: #Abro archivo para escribir (sobrescribo si ya existe)
            for i in range(len(lista)):
                linea = crear_dato_csv(lista[i],",")
                if i != len(lista) -1:
                    archivo.write(linea + "\n")
                else:
                    archivo.write(linea)
        retorno = True
    else:
        retorno = False

    return retorno

def crear_pregunta_en_csv(pregunta: Pregunta, separador: str) -> str:
    """Convierte un objeto Pregunta en una línea lista para guardar en un archivo CSV

    Args:
        pregunta (Pregunta): Objeto Pregunta del cual se extraerán todos los campos para el CSV
        separador (str): Caracter que separará cada valor en la línea (coma)

    Returns:
        str: Cadena representando a la pregunta en formato CSV, sin salto de línea final
    """
    linea = ""
    linea += pregunta.pregunta + separador
    for respuesta in pregunta.respuestas:
        linea += respuesta.respuesta + separador
    #Agrego la respuesta correcta y las estadísticas
    linea += str(pregunta.respuesta_correcta) + separador 
    linea += str(pregunta.porcentaje_de_aciertos) + separador
    linea += str(pregunta.cantidad_de_fallos) + separador
    linea += str(pregunta.cantidad_de_aciertos) + separador
    linea += str(pregunta.cantidad_de_veces_preguntada)

    return linea

def actualizar_csv_de_preguntas(listado_preguntas: list[Pregunta]) -> bool:
    """Actualiza el archivo preguntas.csv sobrescribiéndolo con los datos de todas las preguntas que se pasen por parámetro

    Args:
        listado_preguntas (list[Pregunta]): Lista de objetos Pregunta que representan el estado completo del banco de preguntas después de la partida

    Returns:
        bool: True si el archivo se actualizó correctamente o False si la lista está vacía y no se realiza ninguna acción
    """
    if len(listado_preguntas) > 0:
        with open(PREGUNTAS_CSV_PATH, "w") as archivo:
            for i in range(len(listado_preguntas)):
                pregunta = listado_preguntas[i]
                linea = crear_pregunta_en_csv(pregunta, ",")
                if i != len(listado_preguntas) - 1:
                    archivo.write(linea + "\n")
                else:
                    archivo.write(linea)
        retorno = True
    else:
        retorno = False
    return retorno
    
def generar_json(nombre_archivo:str, lista:list, nombre:str) -> bool: 
    """Agrega nuevos datos al archivo JSON indicado, manteniendo el contenido previo

    Args:
        nombre_archivo (str): Ruta del archivo JSON donde se guardará el historial (ranking.json)
        lista (list): Lista de nuevos datos a agregar (diccionario: puntos, fecha, nombre_del_jugador)
        nombre (str): El nombre que ingresa el jugador. Validación para evitar guardar partidas sin identificar

    Returns:
        bool:  True si los datos se guardaron correctamente o False si el nombre está vacío (no se guarda nada)
    """
    if len(nombre) > 0:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo: #Abro archivo y cargo contenido previo
            contenido = json.load(archivo)
        contenido.extend(lista) #Agrego los nuevos registros al ranking
    
        with open(nombre_archivo,'w') as archivo:  #Reescribo el JSON con el ranking actualizado
            json.dump(contenido, archivo, indent=4)
        retorno = True
    else: 
        retorno = False

    return retorno

