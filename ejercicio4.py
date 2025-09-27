"""
Ejercicio 4
Los teléfonos de una empresa tienen el siguiente formato prefijo-número-extension donde el prefijo es el 
código del país +34, y la extensión tiene dos dígitos (por ejemplo +34-913724710-56). Escribir un 
programa que pregunte por un número de teléfono con este formato y muestre por 
pantalla el número de teléfono sin el prefijo y la extensión.
"""
telefono = input("Ingrese el numero de telefono (formato +34-XXXXXXXXX-XX): ")

partes = telefono.split("-")

numero_no_prefijo_extension = partes[1]

print("Número sin prefijo y sin extensión:", numero_no_prefijo_extension)
