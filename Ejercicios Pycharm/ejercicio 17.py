# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 17
# Mostrar en letras el número de la cara opuesta de un dado.

numero = int(input("Introduce el número del dado (1-6): "))

if numero == 1:
    opuesto = "seis"
elif numero == 2:
    opuesto = "cinco"
elif numero == 3:
    opuesto = "cuatro"
elif numero == 4:
    opuesto = "tres"
elif numero == 5:
    opuesto = "dos"
elif numero == 6:
    opuesto = "uno"
else:
    opuesto = ""

if opuesto == "":
    print("ERROR: número incorrecto.")
else:
    print('En la cara opuesta está el "' + opuesto + '".')
