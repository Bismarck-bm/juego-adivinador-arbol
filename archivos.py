# archivos.py - MANEJO DE ARCHIVOS: guarda y carga el árbol en formato JSON.
# En el archivo el árbol es una lista anidada: pregunta = [texto, hijo_si, hijo_no], respuesta = [texto]
# Ejemplo: ["¿Es un animal?", ["perro"], ["computadora"]]
import json
import os
from arbol import Nodo, Arbol


def nodo_a_lista(nodo):
    # Recursivo: convierte un Nodo (y todo lo que cuelga de él) en listas
    if nodo.es_hoja():
        return [nodo.texto]
    return [nodo.texto, nodo_a_lista(nodo.si), nodo_a_lista(nodo.no)]


def lista_a_nodo(datos):
    # Recursivo: reconstruye los Nodos a partir de las listas; levanta ValueError si el formato es incorrecto
    if not isinstance(datos, list) or len(datos) not in (1, 3):
        raise ValueError("cada nodo debe ser una lista de 1 elemento (respuesta) o 3 (pregunta).")
    if not isinstance(datos[0], str) or datos[0].strip() == "":
        raise ValueError("hay un nodo sin texto.")
    if len(datos) == 1:
        return Nodo(datos[0])
    return Nodo(datos[0], lista_a_nodo(datos[1]), lista_a_nodo(datos[2]))


def guardar(arbol, ruta):
    # Devuelve un mensaje de error o "" si se guardó bien
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(nodo_a_lista(arbol.raiz), archivo, ensure_ascii=False, indent=2)
    except OSError:
        return "No se pudo guardar el archivo: " + ruta
    return ""


def cargar(ruta):
    # Devuelve (arbol, "") si todo salió bien, o (None, mensaje_de_error)
    if not os.path.isfile(ruta):
        return None, "El archivo no existe."
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            texto = archivo.read()
    except (OSError, UnicodeDecodeError):
        return None, "No se pudo leer el archivo."
    if texto.strip() == "":
        return None, "El archivo está vacío."
    try:
        datos = json.loads(texto)
    except ValueError:
        return None, "El archivo está dañado o no tiene formato JSON."
    try:
        raiz = lista_a_nodo(datos)
    except (ValueError, RecursionError) as error:
        return None, "Formato incorrecto: " + str(error)
    return Arbol(raiz), ""
