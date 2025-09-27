"""
Ejercicio 8
Escribir un programa que pregunte por consola el precio de un producto en euros con dos decimales y 
muestre por pantalla 
el número de euros y el número de céntimos del precio introducido.
"""
precio = input("cual es el precio del producto? (ejemplo de como ingresar precio 12.34): ")

partes = precio.split(".")

euros = partes[0]

centimos = partes[1]


print("Euros:", euros)
print("Céntimos:", centimos)
