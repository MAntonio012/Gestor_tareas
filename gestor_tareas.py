import tkinter as tk

# Lista donde se almacenan las tareas
# Cada tarea es una lista: [texto, estado]
# estado = False (pendiente), True (completada)
tareas = []


# Función para actualizar la lista visual en pantalla
def actualizar_lista():
    # Borra todos los elementos actuales del Listbox
    listbox.delete(0, tk.END)

    # Recorre todas las tareas almacenadas
    for tarea, completada in tareas:
        if completada:
            # Inserta la tarea con símbolo de completada
            listbox.insert(tk.END, "✔ " + tarea)
            # Cambia el color a gris
            listbox.itemconfig(tk.END, fg="gray")
        else:
            # Inserta la tarea como pendiente
            listbox.insert(tk.END, "✘ " + tarea)
            # Color negro para tareas pendientes
            listbox.itemconfig(tk.END, fg="black")


# Función para agregar una nueva tarea
def agregar_tarea(event=None):
    # Obtiene el texto del campo de entrada
    texto = entry.get()

    # Verifica que no esté vacío
    if texto != "":
        # Añade la tarea como pendiente
        tareas.append([texto, False])
        # Limpia el campo de entrada
        entry.delete(0, tk.END)
        # Actualiza la lista visual
        actualizar_lista()


# Función para marcar una tarea como completada
def completar_tarea(event=None):
    # Obtiene la tarea seleccionada
    seleccion = listbox.curselection()

    if seleccion:
        index = seleccion[0]
        # Cambia el estado a completado
        tareas[index][1] = True
        # Actualiza la lista
        actualizar_lista()


# Función para eliminar una tarea
def eliminar_tarea(event=None):
    # Obtiene la tarea seleccionada
    seleccion = listbox.curselection()

    if seleccion:
        index = seleccion[0]
        # Elimina la tarea de la lista
        tareas.pop(index)
        # Actualiza la lista
        actualizar_lista()


# Función para cerrar la aplicación
def cerrar_app(event=None):
    ventana.destroy()


# Creación de la ventana principal
ventana = tk.Tk()
ventana.title("Gestor de Tareas")
ventana.geometry("400x400")

# Campo de entrada para escribir nuevas tareas
entry = tk.Entry(ventana, width=40)
entry.pack(pady=10)

# Botón para agregar tarea
# Ejecuta la función agregar_tarea al hacer clic
btn_agregar = tk.Button(ventana, text="Agregar Tarea", command=agregar_tarea)
btn_agregar.pack()

# Botón para marcar tarea como completada
btn_completar = tk.Button(ventana, text="Marcar como completada", command=completar_tarea)
btn_completar.pack()

# Botón para eliminar tarea
btn_eliminar = tk.Button(ventana, text="Eliminar Tarea", command=eliminar_tarea)
btn_eliminar.pack()

# Listbox para mostrar las tareas
listbox = tk.Listbox(ventana, width=50, height=15)
listbox.pack(pady=10)

# Atajos de teclado

# Enter: agregar tarea
ventana.bind("<Return>", agregar_tarea)

# Tecla C: marcar como completada
ventana.bind("c", completar_tarea)

# Tecla Delete: eliminar tarea
ventana.bind("<d>", eliminar_tarea)

# Tecla Escape: cerrar aplicación
ventana.bind("<Escape>", cerrar_app)

# Ejecuta el bucle principal de la aplicación
ventana.mainloop()