import tkinter as tk
from tkinter import messagebox


class Nodo:
    def _init_(self, tarea):
        self.tarea = tarea
        self.siguiente = None


class ListaSimple:
    def __init__(self):
        self.cabeza = None

    def esta_vacia(self):
        return self.cabeza is None

    def agregar_tarea(self, tarea):
        nuevo = Nodo(tarea)

        if self.esta_vacia():
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def mostrar_tareas(self):
        tareas = []
        actual = self.cabeza
        contador = 1

        while actual is not None:
            tareas.append(str(contador) + ". " + actual.tarea)
            actual = actual.siguiente
            contador += 1

        return tareas

    def obtener_dos_nodos(self):
        nodos = []
        actual = self.cabeza
        contador = 0

        while actual is not None and contador < 2:
            nodos.append(actual.tarea)
            actual = actual.siguiente
            contador += 1

        return nodos


class Aplicacion:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Lista de tareas Pendientes")
        self.ventana.geometry("1100x700")
        self.ventana.configure(bg="#f8d9e8")

        self.lista = ListaSimple()

        self.crear_interfaz()

    def crear_interfaz(self):
        marco_principal = tk.Frame(self.ventana, bg="#fdebf3", bd=0)
        marco_principal.place(relx=0.5, rely=0.5, anchor="center", width=980, height=560)

        titulo = tk.Label(
            marco_principal,
            text="Lista de Tareas Pendientes",
            font=("Arial", 28, "bold"),
            bg="#fdebf3",
            fg="#5c2a43"
        )
        titulo.pack(pady=(40, 10))

        subtitulo = tk.Label(
            marco_principal,
            text="Ingrese una tarea para almacenarla en la lista simple",
            font=("Arial", 14),
            bg="#fdebf3",
            fg="#6f4b5e"
        )
        subtitulo.pack(pady=(0, 20))

        self.entrada_tarea = tk.Entry(
            marco_principal,
            font=("Arial", 16),
            width=60,
            bd=2,
            relief="solid",
            justify="left"
        )
        self.entrada_tarea.pack(pady=10, ipady=12)

        marco_botones = tk.Frame(marco_principal, bg="#fdebf3")
        marco_botones.pack(pady=20)

        boton_agregar = tk.Button(
            marco_botones,
            text="Agregar tarea",
            font=("Arial", 14, "bold"),
            bg="#e8b7cc",
            fg="#4a2236",
            width=15,
            height=2,
            relief="raised",
            command=self.agregar_tarea
        )
        boton_agregar.grid(row=0, column=0, padx=18)

        boton_mostrar = tk.Button(
            marco_botones,
            text="Mostrar tareas",
            font=("Arial", 14, "bold"),
            bg="#e8b7cc",
            fg="#4a2236",
            width=15,
            height=2,
            relief="raised",
            command=self.mostrar_tareas
        )
        boton_mostrar.grid(row=0, column=1, padx=18)

        marco_salida = tk.Frame(marco_principal, bg="#fdebf3")
        marco_salida.pack(pady=10)

        self.area_texto = tk.Text(
            marco_salida,
            width=82,
            height=10,
            font=("Arial", 13),
            bd=2,
            relief="solid",
            wrap="word"
        )
        self.area_texto.grid(row=0, column=0)

        barra = tk.Scrollbar(marco_salida, command=self.area_texto.yview)
        barra.grid(row=0, column=1, sticky="ns")
        self.area_texto.config(yscrollcommand=barra.set)

        etiqueta_nodos = tk.Label(
            marco_principal,
            text="Visualización de 2 nodos",
            font=("Arial", 13, "bold"),
            bg="#fdebf3",
            fg="#5c2a43"
        )
        etiqueta_nodos.pack(pady=(20, 8))

        self.canvas_nodos = tk.Canvas(
            marco_principal,
            width=760,
            height=120,
            bg="#fff6fa",
            bd=2,
            relief="solid",
            highlightthickness=0
        )
        self.canvas_nodos.pack()

        self.dibujar_nodos()

    def agregar_tarea(self):
        tarea = self.entrada_tarea.get().strip()

        if tarea == "":
            messagebox.showwarning("Aviso", "Por favor ingrese una tarea")
            return

        self.lista.agregar_tarea(tarea)
        self.entrada_tarea.delete(0, tk.END)
        self.mostrar_tareas()
        self.dibujar_nodos()

        messagebox.showinfo("Éxito", "La tarea fue agregada correctamente")

    def mostrar_tareas(self):
        self.area_texto.delete("1.0", tk.END)

        tareas = self.lista.mostrar_tareas()

        if len(tareas) == 0:
            self.area_texto.insert(tk.END, "No hay tareas registradas en la lista.")
        else:
            for tarea in tareas:
                self.area_texto.insert(tk.END, tarea + "\n")

    def dibujar_nodos(self):
        self.canvas_nodos.delete("all")

        nodos = self.lista.obtener_dos_nodos()

        if len(nodos) == 0:
            self.canvas_nodos.create_text(
                380,
                60,
                text="Aún no hay nodos en la lista",
                font=("Arial", 14, "bold"),
                fill="#7a3e65"
            )
            return

        x1 = 80
        y1 = 30
        ancho = 220
        alto = 60

        self.canvas_nodos.create_rectangle(
            x1, y1, x1 + ancho, y1 + alto,
            fill="#f7c7da",
            outline="#b76e8a",
            width=2
        )
        self.canvas_nodos.create_text(
            x1 + 110, y1 + 18,
            text="Nodo 1",
            font=("Arial", 12, "bold"),
            fill="#5c2a43"
        )
        self.canvas_nodos.create_text(
            x1 + 110, y1 + 42,
            text=nodos[0],
            font=("Arial", 11),
            fill="#4a2236"
        )

        if len(nodos) >= 2:
            x2 = 460

            self.canvas_nodos.create_line(
                x1 + ancho, y1 + 30, x2, y1 + 30,
                arrow=tk.LAST,
                width=3,
                fill="#b76e8a"
            )

            self.canvas_nodos.create_rectangle(
                x2, y1, x2 + ancho, y1 + alto,
                fill="#f4b8d0",
                outline="#b76e8a",
                width=2
            )
            self.canvas_nodos.create_text(
                x2 + 110, y1 + 18,
                text="Nodo 2",
                font=("Arial", 12, "bold"),
                fill="#5c2a43"
            )
            self.canvas_nodos.create_text(
                x2 + 110, y1 + 42,
                text=nodos[1],
                font=("Arial", 11),
                fill="#4a2236"
            )
        else:
            self.canvas_nodos.create_line(
                x1 + ancho, y1 + 30, x1 + 330, y1 + 30,
                arrow=tk.LAST,
                width=3,
                fill="#b76e8a"
            )
            self.canvas_nodos.create_text(
                x1 + 390, y1 + 30,
                text="None",
                font=("Arial", 14, "bold"),
                fill="#7a3e65"
            )


if __name__ == "__main__":
    ventana = tk.Tk()
    app = Aplicacion(ventana)
    ventana.mainloop()