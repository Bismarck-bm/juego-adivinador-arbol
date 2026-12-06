# pruebas.py - Reproduce la "Prueba guiada" del enunciado SIN abrir ventanas. Uso: python pruebas.py
import os
import tempfile
import archivos
from arbol import Arbol

carpeta = tempfile.mkdtemp()                 # carpeta temporal: no toca los archivos de datos/
ruta = os.path.join(carpeta, "prueba.json")
resultados = []


def verificar(nombre, condicion):
    resultados.append(condicion)
    print(("OK    " if condicion else "FALLA ") + nombre)


def jugar(arbol, respuestas):
    # Recorre el árbol con una lista de True/False y deja el árbol parado en una hoja
    arbol.reiniciar()
    for r in respuestas:
        arbol.responder(r)


def aprender(arbol, respuestas, nueva, pregunta, es_si):
    jugar(arbol, respuestas)
    error = arbol.aprender(nueva, pregunta, es_si)
    archivos.guardar(arbol, ruta)            # igual que hace la interfaz después de aprender
    return error


a = Arbol()
verificar("Inicial: 3 nodos, 1 pregunta, 2 hojas", (a.contar_nodos(), a.contar_hojas()) == (3, 2))

jugar(a, [True])
verificar("Partida 1: llega a la hoja perro y no cambia el árbol", a.en_hoja() and a.actual.texto == "perro" and a.contar_nodos() == 3)

verificar("Partida 2: aprende gato", aprender(a, [True], "gato", "¿Maúlla?", True) == "" and a.contar_nodos() == 5)
verificar("Partida 3: aprende águila", aprender(a, [True, False], "águila", "¿Puede volar?", True) == "" and a.contar_nodos() == 7)
verificar("Partida 4: aprende carro", aprender(a, [False], "carro", "¿Sirve para transportarse?", True) == "" and a.contar_nodos() == 9)
verificar("Partida 5: aprende delfín", aprender(a, [True, False, False], "delfín", "¿Vive en el agua?", True) == "" and a.contar_nodos() == 11)
jugar(a, [True, True])
verificar("Partida 6: reconoce gato sin agregar nodos", a.actual.texto == "gato" and a.contar_nodos() == 11)
verificar("Resumen: 11 nodos, 5 preguntas, 6 hojas (N = 2R - 1)", (a.contar_nodos(), a.contar_hojas()) == (11, 6) and a.contar_nodos() == 2 * a.contar_hojas() - 1)

jugar(a, [True])
verificar("Reiniciar vuelve a la raíz", (a.reiniciar(), a.actual is a.raiz)[1])

b, error = archivos.cargar(ruta)
verificar("Cargar el archivo guardado conserva los 6 elementos", error == "" and b.contar_hojas() == 6 and b.contar_nodos() == 11)
jugar(b, [True, True])
verificar("El árbol cargado recorre bien hasta gato", b.actual.texto == "gato")

# Validaciones
c = Arbol()
jugar(c, [True])
verificar("Pregunta vacía no modifica el árbol", c.aprender("gato", "   ", True) != "" and c.contar_nodos() == 3)
verificar("Respuesta vacía no modifica el árbol", c.aprender("", "¿Maúlla?", True) != "" and c.contar_nodos() == 3)
verificar("Sin elegir Sí/No no modifica el árbol", c.aprender("gato", "¿Maúlla?", None) != "" and c.contar_nodos() == 3)

# Cuando la respuesta nueva es No: va en la rama No y la anterior se conserva en Sí
d = Arbol()
aprender(d, [True], "lobo", "¿Es doméstico?", False)
verificar("Respuesta nueva con No: nueva en rama No, anterior en Sí", d.raiz.si.texto == "¿Es doméstico?" and d.raiz.si.no.texto == "lobo" and d.raiz.si.si.texto == "perro")

# Archivos incorrectos: no deben cerrar el programa, deben devolver un mensaje claro
def archivo_con(texto):
    p = os.path.join(carpeta, "malo.json")
    with open(p, "w", encoding="utf-8") as f:
        f.write(texto)
    return p

verificar("Archivo que no existe", archivos.cargar(os.path.join(carpeta, "nada.json"))[0] is None)
verificar("Archivo vacío", archivos.cargar(archivo_con(""))[1] == "El archivo está vacío.")
verificar("Archivo dañado", "dañado" in archivos.cargar(archivo_con("[[[ esto no es json"))[1])
verificar("Formato incorrecto (lista de 2 elementos)", "Formato incorrecto" in archivos.cargar(archivo_con('["a", ["b"]]'))[1])
verificar("Formato incorrecto (texto vacío)", "Formato incorrecto" in archivos.cargar(archivo_con('["  "]'))[1])
verificar("Formato incorrecto (número en vez de texto)", "Formato incorrecto" in archivos.cargar(archivo_con('[5]'))[1])
verificar("Guardar en una ruta imposible no cierra el programa", archivos.guardar(a, os.path.join(carpeta, "no_existe", "x.json")) != "")

# Los 5 archivos de ejemplo
datos = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos")
ejemplos = [n for n in os.listdir(datos) if n != "arbol_guardado.json" and n.endswith(".json")]
verificar("Hay 5 archivos de ejemplo", len(ejemplos) == 5)
for n in ejemplos:
    arbol, error = archivos.cargar(os.path.join(datos, n))
    verificar(n + " carga y tiene al menos 10 respuestas", error == "" and arbol.contar_hojas() >= 10)

print()
print(str(sum(resultados)) + " de " + str(len(resultados)) + " pruebas correctas")
