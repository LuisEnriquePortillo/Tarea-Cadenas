"""
Ejercicio 6
Escribir un programa que pida al usuario que introduzca una frase en la consola y una vocal, y 
después muestre por pantalla la misma 
frase pero con la vocal introducida en mayúscula.
"""
frase = input("Contame una frase: ")

vocal = input("Escoge una vocal: ")


frase_modificada = frase.replace(vocal, vocal.upper())
print("Frase cambiada:", frase_modificada)
