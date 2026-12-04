import tkinter as tk
from tkinter import messagebox
 
def avisar():
    messagebox.showinfo("Aviso", "Archivo guardado")
 
def salir():
    # askyesno devuelve True o False
    if messagebox.askyesno("Salir", "¿Cerrar el programa?"):
        ventana.destroy()
    else:
        messagebox.showinfo("Aviso", "Seguimos trabajando")
 
ventana = tk.Tk()
ventana.title("Messagebox")
ventana.geometry("300x150")
 
tk.Button(ventana, text="Mostrar aviso", command=avisar).pack(pady=15)
tk.Button(ventana, text="Salir", command=salir).pack(pady=5)
 
ventana.mainloop()