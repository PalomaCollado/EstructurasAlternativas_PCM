# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 12
# Comprobar si un año es bisiesto.

anio = int(input("Introduce un año: "))

if anio % 400 == 0:
    print("El año es bisiesto.")
elif anio % 100 == 0:
    print("El año no es bisiesto.")
elif anio % 4 == 0:
    print("El año es bisiesto.")
else:
    print("El año no es bisiesto.")
