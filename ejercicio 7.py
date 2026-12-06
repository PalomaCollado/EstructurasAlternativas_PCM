# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 7
# Calcular una potencia según el signo del exponente.

base = float(input("Introduce la base: "))
exponente = int(input("Introduce el exponente: "))

if exponente > 0:
    resultado = base ** exponente
    print("La potencia es:", resultado)
elif exponente == 0:
    print("La potencia es: 1")
else:
    if base == 0:
        print("Error: no se puede elevar 0 a un exponente negativo.")
    else:
        resultado = 1 / (base ** (-exponente))
        print("La potencia es:", resultado)
