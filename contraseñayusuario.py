import random
import string

def obteneriniciales(nombrecompleto):
    partes = nombrecompleto.strip().split()
    iniciales = ''
    for parte in partes:
        if parte:
            iniciales = iniciales + parte[0].upper()
    return iniciales

def generarcontraseña():
    longitud = 5
    numeros = string.digits

    contraseña = ''
    for i in range(longitud):
        contraseña = contraseña + random.choice(numeros)
    return contraseña

print("Generador de Usuario y Contraseña")

nombrecompleto = input("Ingresa tu nombre completo: ")
usuario = obteneriniciales(nombrecompleto)
contraseña = generarcontraseña()

print("")
print("Credenciales generadas:")
print("Usuario: " + usuario)
print("Contraseña: " + contraseña)