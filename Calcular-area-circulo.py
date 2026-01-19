import math


# Paso 1: Solicitar al usuario que ingrese el radio del círculo.

radio= float (input("Por favor, ingrese el radio del círculo: "))

 #Paso 2: Calcular el área del círculo utilizando la fórmula área = π * radio^2

area= math.pi * (radio**2)

#Paso 3: Mostar al usuario el área calculada

print("El área del círculo don radio", radio, "es: ", area)
