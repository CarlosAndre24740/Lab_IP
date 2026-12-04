# Código 4: Mini editor (Menu + Filedialog + Messagebox)
import tkinter as tk
from tkinter import filedialog, messagebox

def abrir():
    ruta = filedialog.askopenfilename(filetypes=[("Texto", "*.txt")])
    if ruta:
        with open(ruta, "r", encoding="utf-8") as f:
            texto.delete("1.0", tk.END)
            texto.insert("1.0", f.read())
        messagebox.showinfo("Aviso", "El archivo se abrió")

def salir():
    if messagebox.askyesno("Salir", "¿Seguro que deseas salir?"):
        ventana.destroy()

ventana = tk.Tk()
ventana.title("Mini editor")
ventana.geometry("400x300")

texto = tk.Text(ventana)
texto.pack()

# Menu
barra = tk.Menu(ventana)
ventana.config(menu=barra)

archivo = tk.Menu(barra, tearoff=0)
archivo.add_command(label="Abrir", command=abrir)
archivo.add_separator()
archivo.add_command(label="Salir", command=salir)
barra.add_cascade(label="Archivo", menu=archivo)

ventana.mainloop()