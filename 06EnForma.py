# el programa debe pedir el nombre y peso del usuario

# Pedimos el nombre del usuario
nombre = input("Introduce tu nombre: ")

# Pedimos el peso y lo convertimos a decimal (float)
peso = float(input("Introduce tu peso en kilos: "))

# Comprobamos si el peso es mayor a 80
if peso > 80:
    print("¡Hola,", nombre + "! Estás pasado de peso.")
else:
    print("¡Hola,", nombre + "! Estás en forma.")