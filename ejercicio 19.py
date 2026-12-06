# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 19
# Mostrar el número de días que tiene un mes.

mes = int(input("Introduce el número del mes (1-12): "))

if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
    print("El mes tiene 31 días.")
elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
    print("El mes tiene 30 días.")
elif mes == 2:
    print("Febrero tiene 28 días, o 29 si el año es bisiesto.")
else:
    print("Error: el mes debe estar entre 1 y 12.")
