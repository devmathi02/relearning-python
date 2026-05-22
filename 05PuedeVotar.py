# el programa debe pedir la edad del usuario y avisar si puede votar o no

# Pedimos el nombre del usuario (entra como texto)
nombre = input("Introduce tu nombre: ")

# Pedimos la edad y la convertimos a un número entero (sin decimales)
edad = int(input("Introduce tu edad: "))

# Comprobamos si la edad es mayor o igual a 18
if edad >= 18:
    print("¡Hola,", nombre + "! Sí puedes votar en las próximas elecciones.")
else:
    print("Lo siento,", nombre + ". Aún no tienes la edad suficiente para votar.")