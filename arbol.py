# arbol.py - LÓGICA del juego (no usa ventanas ni archivos).
# Un árbol binario de decisión: cada pregunta tiene un hijo "si" y un hijo "no"; las hojas son respuestas.


class Nodo:
    """Un nodo del árbol: puede ser una pregunta (tiene hijos) o una respuesta (hoja)."""

    def __init__(self, texto, si=None, no=None):
        self.texto = texto    # la pregunta o la respuesta
        self.si = si          # hijo para la respuesta Sí (otro Nodo o None)
        self.no = no          # hijo para la respuesta No (otro Nodo o None)

    def es_hoja(self):
        return self.si is None and self.no is None


class Arbol:
    """El árbol completo y la partida en curso (el nodo en el que vamos)."""

    def __init__(self, raiz=None):
        if raiz is None:      # árbol por defecto
            raiz = Nodo("¿Es un animal?", Nodo("perro"), Nodo("computadora"))
        self.raiz = raiz
        self.reiniciar()

    def reiniciar(self):
        # Empieza una partida nueva desde la raíz
        self.actual = self.raiz
        self.padre = None     # el nodo de arriba (se necesita para reemplazar la hoja al aprender)
        self.rama = ""        # "si" o "no": por cuál rama bajamos desde el padre

    def en_hoja(self):
        return self.actual.es_hoja()

    def pregunta(self):
        # Texto que se le muestra al usuario
        if self.en_hoja():
            return "¿Estabas pensando en " + self.actual.texto + "?"
        return self.actual.texto

    def responder(self, es_si):
        # Baja por la rama Sí o No (solo se llama cuando NO estamos en una hoja)
        self.padre = self.actual
        if es_si:
            self.rama = "si"
            self.actual = self.actual.si
        else:
            self.rama = "no"
            self.actual = self.actual.no

    def aprender(self, respuesta, pregunta, es_si):
        # Reemplaza la hoja actual por una pregunta nueva con dos ramas.
        # Devuelve un mensaje de error, o "" si se aprendió bien.
        respuesta = respuesta.strip()
        pregunta = pregunta.strip()
        if respuesta == "":
            return "Escriba la respuesta correcta."
        if pregunta == "":
            return "Escriba una pregunta que diferencie las dos respuestas."
        if es_si is None:
            return "Indique si para la nueva respuesta la contestación es Sí o No."
        if respuesta.lower() == self.actual.texto.lower():
            return "Esa es la respuesta que ya se descartó. Escriba otra."
        hoja_vieja = self.actual
        hoja_nueva = Nodo(respuesta)
        if es_si:
            nueva_pregunta = Nodo(pregunta, hoja_nueva, hoja_vieja)
        else:
            nueva_pregunta = Nodo(pregunta, hoja_vieja, hoja_nueva)
        if self.padre is None:           # la hoja era la raíz
            self.raiz = nueva_pregunta
        elif self.rama == "si":
            self.padre.si = nueva_pregunta
        else:
            self.padre.no = nueva_pregunta
        self.actual = nueva_pregunta
        return ""

    def contar_nodos(self, nodo=None, primera=True):
        # Recursivo: nodos totales del árbol
        if primera:
            nodo = self.raiz
        if nodo is None:
            return 0
        return 1 + self.contar_nodos(nodo.si, False) + self.contar_nodos(nodo.no, False)

    def contar_hojas(self, nodo=None, primera=True):
        # Recursivo: cantidad de respuestas finales
        if primera:
            nodo = self.raiz
        if nodo is None:
            return 0
        if nodo.es_hoja():
            return 1
        return self.contar_hojas(nodo.si, False) + self.contar_hojas(nodo.no, False)
