# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 11
# Determinar el tipo de triángulo según sus lados.

a = float(input("Introduce el lado A: "))
b = float(input("Introduce el lado B: "))
c = float(input("Introduce el lado C: "))

if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
    print("Los lados no forman un triángulo.")
else:
    if a == b and b == c:
        print("El triángulo es equilátero.")
    elif a == b or a == c or b == c:
        print("El triángulo es isósceles.")
    else:
        mayor = a
        if b > mayor:
            mayor = b
        if c > mayor:
            mayor = c

        if mayor == a:
            if a ** 2 == b ** 2 + c ** 2:
                print("El triángulo es rectángulo.")
            else:
                print("El triángulo es escaleno.")
        elif mayor == b:
            if b ** 2 == a ** 2 + c ** 2:
                print("El triángulo es rectángulo.")
            else:
                print("El triángulo es escaleno.")
        else:
            if c ** 2 == a ** 2 + b ** 2:
                print("El triángulo es rectángulo.")
            else:
                print("El triángulo es escaleno.")
