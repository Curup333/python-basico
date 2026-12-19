import random

puntaje_jugador = 0
puntaje_pc = 0

while True:
    jugador = input("Elige (piedra, papel, tijera) o 'x para salir': ").strip().lower()

    if jugador not in ["piedra", "papel", "tijera", "x"]:
        print("Opcion invalida intente de nuevo.")
    elif jugador == 'x':
        break
    else:
        pc = random.choice(["piedra","papel", "tijera"])
        print(f"Computadora eligio: {pc}")

        if jugador == pc:
            print("Empate!")
        elif jugador == "papel" and pc == "piedra":
            print("Ganaste la ronda!")
            puntaje_jugador += 1
        elif jugador == "tijera" and pc == "papel":
            print("Ganaste la ronda!")
            puntaje_jugador += 1
        elif jugador == "piedra" and pc == "tijera":
            print("Ganaste la ronda!")
            puntaje_jugador += 1
        else:
            print(f"Perdiste la ronda!")
            puntaje_pc += 1

        print(f"Puntaje -> TU: {puntaje_jugador} | PC: {puntaje_pc}")

print(f"Resultado final -> TU: {puntaje_jugador} | PC: {puntaje_pc}")