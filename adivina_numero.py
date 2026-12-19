import random
numero_secreto = random.randint(1, 100)
intentos = 0

while True:
    numero = int(input("Adivina el numero entre 1 y 100 (7 intentos): "))
    intentos += 1
        
    if numero < numero_secreto:
        print("El numero es mayor.")
    elif numero > numero_secreto:
        print("El numero es menor.")
    else:
        print(f"Encontraste el numero: {numero_secreto}, en {intentos} intentos.")
        break

    if intentos == 7:
        print(f"7 intentos. perdiste el numero secreto es {numero_secreto}")
        break

