# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 16
# Calcular el coste de una llamada y el impuesto correspondiente.
# Se considera que cada minuto de cada tramo tiene el precio indicado.

minutos = float(input("Introduce la duración de la llamada en minutos: "))
dia = input("¿La llamada se realiza en domingo? (S/N): ")

if minutos <= 0:
    print("La duración debe ser mayor que cero.")
else:
    if minutos <= 5:
        coste = minutos * 1.00
    elif minutos <= 8:
        coste = 5 * 1.00 + (minutos - 5) * 0.80
    elif minutos <= 10:
        coste = 5 * 1.00 + 3 * 0.80 + (minutos - 8) * 0.70
    else:
        coste = 5 * 1.00 + 3 * 0.80 + 2 * 0.70 + (minutos - 10) * 0.50

    if dia == "S" or dia == "s":
        porcentaje = 0.03
    else:
        turno = input("Introduce el turno (M para mañana, T para tarde): ")
        if turno == "M" or turno == "m":
            porcentaje = 0.15
        else:
            porcentaje = 0.10

    impuesto = coste * porcentaje
    total = coste + impuesto

    print("Coste de la llamada:", round(coste, 2), "euros")
    print("Impuesto:", round(impuesto, 2), "euros")
    print("Total a pagar:", round(total, 2), "euros")
