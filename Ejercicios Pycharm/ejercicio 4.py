# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 4
# Mostrar la división si el segundo número no es cero.

numero1 = float(input("Introduce el primer número: "))
numero2 = float(input("Introduce el segundo número: "))

if numero2 != 0:
    division = numero1 / numero2
    print("El resultado de la división es:", division)
else:
    print("Aviso: no se puede dividir entre cero.")
