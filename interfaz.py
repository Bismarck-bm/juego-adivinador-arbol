# interfaz.py - INTERFAZ GRÁFICA (Tkinter). Solo muestra cosas y llama a Arbol y a archivos; no tiene lógica del árbol.
import os
import tkinter as tk
from tkinter import filedialog, messagebox
import archivos
from arbol import Arbol

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_DEFECTO = os.path.join(CARPETA, "datos", "arbol_guardado.json")   # donde se guarda si no se cargó un archivo


class Aplicacion:
    def __init__(self, ventana):
        self.ventana = ventana
        ventana.title("Adivina en qué estoy pensando")
        ventana.geometry("520x420")
        self.arbol = Arbol()            # árbol por defecto
        self.ruta = RUTA_DEFECTO
        self.crear_inicio()
        self.crear_juego()
        self.crear_aprender()
        self.mostrar(self.f_inicio)

    # ---------- construcción de las 3 pantallas ----------
    def crear_inicio(self):
        self.f_inicio = tk.Frame(self.ventana)
        tk.Label(self.f_inicio, text="Adivina en qué estoy pensando", font=("Arial", 18, "bold")).pack(pady=20)
        tk.Label(self.f_inicio, wraplength=440,
                 text="Piensa en algo (un animal, un objeto...). Yo te haré preguntas de Sí o No "
                      "e intentaré adivinar. Si fallo, me enseñas y aprendo.").pack(pady=10)
        self.lbl_archivo = tk.Label(self.f_inicio, text="Árbol: por defecto", fg="gray")
        self.lbl_archivo.pack(pady=5)
        tk.Button(self.f_inicio, text="Iniciar partida", command=self.iniciar_partida).pack(pady=5)
        tk.Button(self.f_inicio, text="Cargar árbol desde archivo", command=self.cargar_archivo).pack(pady=5)
        tk.Button(self.f_inicio, text="Salir", command=self.ventana.destroy).pack(pady=5)

    def crear_juego(self):
        self.f_juego = tk.Frame(self.ventana)
        self.lbl_pregunta = tk.Label(self.f_juego, font=("Arial", 15), wraplength=450)
        self.lbl_pregunta.pack(pady=40)
        self.f_respuestas = tk.Frame(self.f_juego)          # botones Sí / No
        tk.Button(self.f_respuestas, text="Sí", width=10, command=lambda: self.responder(True)).pack(side="left", padx=10)
        tk.Button(self.f_respuestas, text="No", width=10, command=lambda: self.responder(False)).pack(side="left", padx=10)
        self.f_fin = tk.Frame(self.f_juego)                 # botones del final de la partida
        tk.Button(self.f_fin, text="Nueva partida", command=self.iniciar_partida).pack(side="left", padx=10)
        tk.Button(self.f_fin, text="Menú", command=lambda: self.mostrar(self.f_inicio)).pack(side="left", padx=10)
        tk.Button(self.f_fin, text="Salir", command=self.ventana.destroy).pack(side="left", padx=10)

    def crear_aprender(self):
        self.f_aprender = tk.Frame(self.ventana)
        tk.Label(self.f_aprender, text="No logré adivinar. ¡Enséñame!", font=("Arial", 14, "bold")).pack(pady=15)
        tk.Label(self.f_aprender, text="¿En qué estabas pensando?").pack()
        self.entrada_respuesta = tk.Entry(self.f_aprender, width=45)
        self.entrada_respuesta.pack(pady=5)
        self.lbl_diferencia = tk.Label(self.f_aprender, wraplength=450)
        self.lbl_diferencia.pack(pady=(10, 0))
        self.entrada_pregunta = tk.Entry(self.f_aprender, width=45)
        self.entrada_pregunta.pack(pady=5)
        tk.Label(self.f_aprender, text="Para tu respuesta, la contestación a esa pregunta es:").pack(pady=(10, 0))
        self.var_si_no = tk.StringVar(value="")             # "" = sin elegir, "si" o "no"
        tk.Radiobutton(self.f_aprender, text="Sí", variable=self.var_si_no, value="si").pack()
        tk.Radiobutton(self.f_aprender, text="No", variable=self.var_si_no, value="no").pack()
        tk.Button(self.f_aprender, text="Guardar lo aprendido", command=self.aprender).pack(pady=8)
        tk.Button(self.f_aprender, text="Cancelar", command=self.cancelar_aprender).pack()

    def mostrar(self, pantalla):
        # Oculta las 3 pantallas y muestra solo la indicada
        for f in (self.f_inicio, self.f_juego, self.f_aprender):
            f.pack_forget()
        pantalla.pack(fill="both", expand=True)

    # ---------- acciones de los botones (solo llaman a la lógica) ----------
    def iniciar_partida(self):
        self.arbol.reiniciar()
        self.mostrar(self.f_juego)
        self.f_fin.pack_forget()
        self.f_respuestas.pack()
        self.lbl_pregunta.config(text=self.arbol.pregunta())

    def responder(self, es_si):
        if self.arbol.en_hoja():                  # estamos adivinando
            if es_si:
                self.terminar("¡Gané! Adiviné en lo que pensabas.")
            else:
                self.abrir_aprender()
        else:                                     # estamos en una pregunta
            self.arbol.responder(es_si)
            self.lbl_pregunta.config(text=self.arbol.pregunta())

    def terminar(self, mensaje):
        self.lbl_pregunta.config(text=mensaje)
        self.f_respuestas.pack_forget()
        self.f_fin.pack()
        self.mostrar(self.f_juego)

    def abrir_aprender(self):
        self.entrada_respuesta.delete(0, "end")
        self.entrada_pregunta.delete(0, "end")
        self.var_si_no.set("")
        self.lbl_diferencia.config(text="Escribe una pregunta que diferencie tu respuesta de «" + self.arbol.actual.texto + "»")
        self.mostrar(self.f_aprender)

    def aprender(self):
        eleccion = self.var_si_no.get()
        es_si = None if eleccion == "" else eleccion == "si"
        error = self.arbol.aprender(self.entrada_respuesta.get(), self.entrada_pregunta.get(), es_si)
        if error != "":
            messagebox.showerror("Falta información", error)
            return
        error = archivos.guardar(self.arbol, self.ruta)        # guardado automático
        if error != "":
            messagebox.showwarning("Aviso", error)
            self.terminar("Aprendí algo nuevo, pero no se pudo guardar el archivo.")
        else:
            self.terminar("¡Aprendí algo nuevo! El árbol se guardó en " + os.path.basename(self.ruta))

    def cancelar_aprender(self):
        self.terminar("No se agregó nada al árbol.")

    def cargar_archivo(self):
        ruta = filedialog.askopenfilename(title="Elegir árbol", filetypes=[("Árbol JSON", "*.json"), ("Todos", "*.*")])
        if ruta == "":
            return                                             # el usuario canceló
        arbol, error = archivos.cargar(ruta)
        if error != "":
            messagebox.showerror("No se pudo cargar", error + "\nSe continúa con el árbol actual.")
            return
        self.arbol = arbol
        self.ruta = ruta
        self.lbl_archivo.config(text="Árbol: " + os.path.basename(ruta))
        messagebox.showinfo("Listo", "Árbol cargado: " + str(arbol.contar_hojas()) + " respuestas.")
