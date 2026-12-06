# Árbol de Decisión Interactivo: "Adivina en qué estoy pensando"

Juego en Python con interfaz gráfica (Tkinter). El programa hace preguntas de Sí/No, recorre un árbol binario
hasta una respuesta e intenta adivinar. Si falla, aprende una pregunta y una respuesta nuevas y guarda el árbol en un archivo.

Proyecto desarrollado como parte de la carrera de Ingeniería en Computación del Instituto Tecnológico de Costa Rica (TEC).

## Conceptos aplicados
- **Árboles binarios:** cada pregunta es un nodo con dos hijos (Sí y No) y cada respuesta es una hoja.
- **Recursión:** para recorrer, contar nodos y convertir el árbol a JSON y de vuelta.
- **Programación orientada a objetos:** clases `Nodo`, `Arbol` y `Aplicacion`, con la lógica separada de la interfaz.
- **Persistencia de datos:** el árbol se guarda y se carga en JSON, con validación del formato.
- **Interfaz gráfica** con Tkinter y **pruebas automáticas** sin abrir ventanas.

## Requisitos
- Python 3.8 o superior. Tkinter viene incluido con Python en Windows y macOS.
  (En algunas distribuciones de Linux hay que instalarlo: `sudo apt install python3-tk`.)
- No se instalan librerías externas.

## Ejecución
```
python main.py
```

## Uso
1. En la pantalla inicial se puede **Iniciar partida** con el árbol por defecto, o **Cargar árbol desde archivo** (por ejemplo uno de `datos/`).
2. Piensa en algo y responde **Sí** o **No** a las preguntas.
3. Al llegar a una respuesta, el programa pregunta "¿Estabas pensando en ...?".
   - Si acierta: mensaje de victoria y se puede jugar otra partida.
   - Si falla: pide la respuesta correcta, una pregunta que la diferencie de la anterior y si para la nueva respuesta la contestación es Sí o No.
     El árbol se actualiza y **se guarda automáticamente**.
4. Si se cargó un archivo, lo aprendido se guarda en ese mismo archivo. Con el árbol por defecto se guarda en `datos/arbol_guardado.json`.

## Estructura del proyecto
| Archivo | Contenido |
|---|---|
| `main.py` | Punto de entrada |
| `arbol.py` | Lógica: clases `Nodo` y `Arbol` (recorrido, aprendizaje, conteo) |
| `archivos.py` | Cargar y guardar el árbol en JSON, con validaciones |
| `interfaz.py` | Ventana Tkinter: clase `Aplicacion` |
| `pruebas.py` | Reproduce una prueba guiada sin abrir ventanas |
| `datos/` | 5 árboles de ejemplo (11 a 13 respuestas cada uno) |
| `Documento_diseno.docx` | Documento de diseño orientado a objetos |

## Formato del archivo
El árbol se guarda como listas anidadas en JSON. Una pregunta es `[texto, hijo_si, hijo_no]` y una respuesta es `[texto]`:
```
["¿Es un animal?", ["perro"], ["computadora"]]
```

## Pruebas
```
python pruebas.py
```
Usa una carpeta temporal, así que no modifica los archivos de `datos/`.

## Autor
**Bismarck Herrera Gomez** · [github.com/Bismarck-bm](https://github.com/Bismarck-bm)
