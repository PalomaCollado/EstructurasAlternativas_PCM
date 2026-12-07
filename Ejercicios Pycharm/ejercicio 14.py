# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 14
# Calcular la ganancia por la venta de uva según tipo y tamaño.

precio_inicial = float(input("Introduce el precio inicial por kilo: "))
kilos = float(input("Introduce los kilos de uva entregados: "))
tipo = input("Introduce el tipo de uva (A/B): ")
tamano = int(input("Introduce el tamaño (1/2): "))

if kilos < 0 or precio_inicial < 0:
    print("Error: el precio y los kilos no pueden ser negativos.")
elif (tipo == "A" or tipo == "B") and (tamano == 1 or tamano == 2):
    if tipo == "A" and tamano == 1:
        precio_final = precio_inicial + 0.20
    elif tipo == "A" and tamano == 2:
        precio_final = precio_inicial + 0.30
    elif tipo == "B" and tamano == 1:
        precio_final = precio_inicial - 0.30
    else:
        precio_final = precio_inicial - 0.50

    ganancia = precio_final * kilos
    print("Precio final por kilo:", precio_final, "euros")
    print("Ganancia total:", ganancia, "euros")
else:
    print("Error: el tipo debe ser A o B y el tamaño 1 o 2.")
