import random

# Opciones disponibles
opciones = ["piedra", "papel", "tijera"]

# Presentación del juego
print("==============================")
print("     PIEDRA, PAPEL O TIJERA")
print("==============================")

# Solicitar elección al jugador
jugador = input("Elige piedra, papel o tijera: ").lower()

# Generar elección de la computadora
computadora = random.choice(opciones)

# Mostrar elecciones
print("Tu elección:", jugador)
print("Elección de la computadora:", computadora)