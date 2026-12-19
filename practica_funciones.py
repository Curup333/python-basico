def saludar(nombre, saludo="Hola"):
    mensaje = f"{saludo}, {nombre}!"
    return mensaje


def area_rectangulo(base, altura):
    area = base * altura
    return area


def es_par(n):
    return n % 2 == 0


def precio_final(precio, descuento=0):
    aplicar_descuento = precio * (descuento / 100)
    total = precio - aplicar_descuento
    return total


texto = saludar("Ana")
print(texto)
print(saludar("Leo", "Chau"))
print(area_rectangulo(3, 4))
print(es_par(7), es_par(10))
print(precio_final(100))
print(precio_final(100, 20))