import tkinter as tk
from tkinter import Label, Entry, Button
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

APP_USER = os.getenv("APP_USER")
APP_PASSWORD = os.getenv("APP_PASSWORD")

# Función para capturar credenciales
def capturar_credenciales():
    usuario = entrada_usuario.get()
    password = entrada_password.get()
    validar_credenciales(usuario, password)

# Función para validar credenciales
def validar_credenciales(usuario, password):
    if usuario == APP_USER and password == APP_PASSWORD:
        mostrar_mensaje("Acceso correcto", "green")
    else:
        mostrar_mensaje("Usuario o contraseña incorrectos", "red")

# Función para mostrar mensaje
def mostrar_mensaje(texto, color):
    etiqueta_mensaje.config(text=texto, fg=color)

# Ventana principal
ventana = tk.Tk()
ventana.title("Validación de Usuario")
ventana.geometry("300x200")

# Usuario
Label(ventana, text="Usuario").pack()
entrada_usuario = Entry(ventana)
entrada_usuario.pack()

# Contraseña
Label(ventana, text="Contraseña").pack()
entrada_password = Entry(ventana, show="*")
entrada_password.pack()

# Botón
Button(ventana, text="Ingresar", command=capturar_credenciales).pack(pady=10)

# Mensaje
etiqueta_mensaje = Label(ventana, text="")
etiqueta_mensaje.pack()

ventana.mainloop()