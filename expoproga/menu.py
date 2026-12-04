# Código 1: Menu (barra de opciones)
import tkinter as tk

def abrir():
    mensaje.config(text="Elegiste Abrir")

ventana = tk.Tk()
ventana.title("Mi aplicación")
ventana.geometry("300x150")

# Crear la barra y conectarla a la ventana
barra = tk.Menu(ventana)
ventana.config(menu=barra)

# Crear el menú Archivo
archivo = tk.Menu(barra, tearoff=0)
archivo.add_command(label="Abrir", command=abrir)
archivo.add_separator()
archivo.add_command(label="Salir", command=ventana.quit)
barra.add_cascade(label="Archivo", menu=archivo)

mensaje = tk.Label(ventana, text="Usa el menú Archivo")
mensaje.pack(pady=40)

ventana.mainloop()