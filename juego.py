
import random

# Opciones disponibles
opciones = ["piedra", "papel", "tijera"]

def jugar():
    print("==============================")
    print("    PIEDRA, PAPEL O TIJERA")
    print("==============================")

    # Bucle principal del juego
    while True:
        jugador = input("\nElige piedra, papel o tijera: ").lower().strip()

        # Validar la elección del jugador
        if jugador not in opciones:
            print("Opción no válida. Inténtalo nuevamente.")
            continue

        # Elección aleatoria de la computadora
        computadora = random.choice(opciones)

        print("Tu elección:", jugador)
        print("Computadora:", computadora)

        # Determinar el resultado
        if jugador == computadora:
            print("¡Empate!")
        elif (jugador == "piedra" and computadora == "tijera") or \
             (jugador == "papel" and computadora == "piedra") or \
             (jugador == "tijera" and computadora == "papel"):
            print("¡Ganaste!")
        else:
            print("¡Perdiste!")

        # Preguntar si desea continuar
        continuar = input("\n¿Quieres jugar otra vez? (si/no): ").lower().strip()

        if continuar not in ["si", "sí", "s"]:
            print("¡Gracias por jugar!")
            break


# Iniciar el programa
jugar()
