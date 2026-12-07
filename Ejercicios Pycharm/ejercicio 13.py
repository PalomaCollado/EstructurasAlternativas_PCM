# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 13
# Comprobar si una fecha es correcta.

dia = int(input("Introduce el día: "))
mes = int(input("Introduce el mes: "))
anio = int(input("Introduce el año: "))

if anio < 1 or mes < 1 or mes > 12:
    print("La fecha no es correcta.")
else:
    if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
        dias_mes = 31
    elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
        dias_mes = 30
    else:
        if anio % 400 == 0 or (anio % 4 == 0 and anio % 100 != 0):
            dias_mes = 29
        else:
            dias_mes = 28

    if dia >= 1 and dia <= dias_mes:
        print("La fecha es correcta.")
    else:
        print("La fecha no es correcta.")
