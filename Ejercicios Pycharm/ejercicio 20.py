# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 20
# Calcular el coste del envío según el peso y la zona.
# Se utilizan las tarifas de la tabla: euros por gramo.

peso = float(input("Introduce el peso del paquete en kilogramos: "))
zona = int(input("Introduce la zona (1-5): "))

if peso <= 0:
    print("El peso debe ser mayor que cero.")
elif peso > 5:
    print("Entrega rechazada: los paquetes de más de 5 kg no se transportan.")
elif zona < 1 or zona > 5:
    print("Error: la zona debe estar entre 1 y 5.")
else:
    gramos = peso * 1000

    if zona == 1:
        coste_gramo = 24
        destino = "América del Norte"
    elif zona == 2:
        coste_gramo = 20
        destino = "América Central"
    elif zona == 3:
        coste_gramo = 21
        destino = "América del Sur"
    elif zona == 4:
        coste_gramo = 10
        destino = "Europa"
    else:
        coste_gramo = 18
        destino = "Asia"

    coste_total = gramos * coste_gramo
    print("Destino:", destino)
    print("Coste del envío:", coste_total, "euros")
