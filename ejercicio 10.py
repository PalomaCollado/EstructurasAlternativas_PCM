# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 10
# Clasificar la posición de dos circunferencias.

x1 = float(input("Introduce x1: "))
y1 = float(input("Introduce y1: "))
r1 = float(input("Introduce el radio de la primera circunferencia: "))

x2 = float(input("Introduce x2: "))
y2 = float(input("Introduce y2: "))
r2 = float(input("Introduce el radio de la segunda circunferencia: "))

if r1 <= 0 or r2 <= 0:
    print("Error: los radios deben ser positivos.")
else:
    distancia = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    suma_radios = r1 + r2
    diferencia_radios = abs(r1 - r2)

    if distancia == 0 and r1 == r2:
        print("Las circunferencias son coincidentes.")
    elif distancia == 0:
        print("Las circunferencias son concéntricas.")
    elif distancia > suma_radios:
        print("Las circunferencias son exteriores.")
    elif distancia == suma_radios:
        print("Las circunferencias son tangentes exteriores.")
    elif distancia > diferencia_radios:
        print("Las circunferencias son secantes.")
    elif distancia == diferencia_radios:
        print("Las circunferencias son tangentes interiores.")
    else:
        print("Las circunferencias son interiores.")
