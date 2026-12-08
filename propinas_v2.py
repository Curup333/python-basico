while True:
    total_cuenta = float(input("Total de la cuenta: "))

    if total_cuenta <= 0:
        print("Cuenta invalida intente de nuevo!")
    else:
        while True:
            servicio = input("Servicio (bueno/regular/malo): ")
            servicio_limpio = servicio.strip().lower()

            if servicio_limpio == "bueno":
                porcentaje = 0.15
                break
            elif servicio_limpio == "regular":
                porcentaje = 0.10
                break
            elif servicio_limpio == "malo":
                porcentaje = 0.05
                break
            else:
                print("Datos invalidos")

        propina = total_cuenta * porcentaje
        total = total_cuenta + propina
        print(f"Propina: ${propina:.2f} - Total a pagar: ${total:.2f}")

        nueva_cuenta = input("Quieres pagar otra factura (s/n): ")
        nueva_cuenta_limpia = nueva_cuenta.strip().lower()

        if nueva_cuenta_limpia == "s" or nueva_cuenta_limpia == "si":
            continue
        elif nueva_cuenta_limpia == "n" or nueva_cuenta_limpia =="no":
            print("Gracias por tu consumo!")
            break
        else:
            print("Datos invalidos")
            break