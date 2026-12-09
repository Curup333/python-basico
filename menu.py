while True:
    print("--- MENU ---")
    print("1. Tabla de multiplicar")
    print("2. Es primo?")
    print("3. Factorial")
    print("4. Salir")

    opcion = input("Elige una opcion: ")
    opcion_limpia = opcion.strip()

    if opcion_limpia == "1":
        numero = int(input("Ingrese un numero: "))
        for n in range(1, 11):
            print(f"{numero} X {n} = {numero * n}")

    elif opcion_limpia == "2":
        numero = int(input("Numero: "))

        if numero <= 1:
            print(f"{numero} no es primo.")
        else:
            divisor = 2
            es_primo = True

            while divisor * divisor <= numero:
                if numero % divisor == 0:
                    es_primo = False
                    break
                divisor = divisor + 1

            if es_primo:
                print(f"{numero} es primo.")
            elif numero % divisor == 0:
                print(f"{numero} no es primo (es divisible por {divisor}.)")
            else:
                print(f"{numero} no es primo.")

    elif opcion_limpia == "3":
        numero = int(input("Ingresa un numero: "))
        factorial = 1
        if numero < 0:
            print("El factorial de un numero negativo no existe.")
        else:
            for n in range(numero, 0, -1):
                factorial = factorial * n
            print(f"{numero}! = {factorial}")

    elif opcion_limpia == "4":
        print("Chau!")
        break

    else:
        print("Opcion invalida. intente de nuevo.")