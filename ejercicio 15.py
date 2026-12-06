# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 15
# Calcular el coste del autobús y el precio por alumno.

alumnos = int(input("Introduce el número de alumnos: "))

if alumnos <= 0:
    print("El número de alumnos debe ser mayor que cero.")
else:
    if alumnos >= 100:
        precio_alumno = 65
        pago_compania = alumnos * precio_alumno
    elif alumnos >= 50:
        precio_alumno = 70
        pago_compania = alumnos * precio_alumno
    elif alumnos >= 30:
        precio_alumno = 95
        pago_compania = alumnos * precio_alumno
    else:
        pago_compania = 4000
        precio_alumno = pago_compania / alumnos

    print("Pago a la compañía de autobuses:", pago_compania, "euros")
    print("Cada alumno debe pagar:", precio_alumno, "euros")
