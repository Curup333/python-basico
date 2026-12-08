while True:
    print("\n--- CONVERSOR ---")
    print("1. Kilometros a millas")
    print("2. Celcius a Fahrenheit")
    print("3. Kilogramos a libras")
    print("4. Salir")

    opcion = input("Ingresa una opcion: ")
    opcion_limpia = opcion.strip()

    if opcion_limpia == "1":
        while True:
            print("\n--- Kilometros a millas ---")
            klm = input("Ingrea los kilometros ('x' para salir): ")

            if klm.strip() == "x":
                break

            klm_float = float(klm)

            if klm_float < 0:
                print("Ingresa un valor valido.")
            else:
                klm_conversor = klm_float * 0.621371
                print(f"{klm_float:.2f} Kilometros = {klm_conversor:.2f} Millas")

    elif opcion_limpia == "2":
        while True:
            print("\n--- Celcius a Fahrenheit ---")
            celcius = input("Ingrea los Celcius ('x' para salir): ")

            if celcius.strip() == "x":
                break

            celcius_float = float(celcius)

            celcius_conversor = celcius_float * 9 / 5 + 32
            print(f"{celcius_float:.2f} Celcius = {celcius_conversor:.2f} Fahrenheit")

    elif opcion_limpia == "3":
        while True:
            print("\n--- Kilogramos a libras ---")
            kg = input("Ingrea los Kilogramos ('x' para salir): ")

            if kg.strip() == "x":
                break

            kg_float = float(kg)

            if kg_float < 0:
                print("Ingresa un valor valido")
            else:
                kg_conversor = kg_float * 2.20462
                print(f"{kg_float:.2f} Kilogramos = {kg_conversor:.2f} Libras")

    elif opcion_limpia == "4":
        print("\nChau!")
        break

    else:
        print("Opcion invalida. Intenta denuevo.")