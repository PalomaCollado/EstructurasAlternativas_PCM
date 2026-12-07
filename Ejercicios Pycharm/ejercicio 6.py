# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 6
# Comprobar si una cadena contiene una letra mayúscula.

letra = input("Introduce una letra: ")

if len(letra) == 1 and letra >= "A" and letra <= "Z":
    print("Es una letra mayúscula.")
else:
    print("No es una letra mayúscula.")
