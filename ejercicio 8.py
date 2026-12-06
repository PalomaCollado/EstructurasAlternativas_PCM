# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 06/12/2026

# Ejercicio 8
# Determinar si la persona es aceptada según nota, edad y sexo.

nota = float(input("Introduce la nota: "))
edad = int(input("Introduce la edad: "))
sexo = input("Introduce el sexo (F/M): ")

if nota >= 5 and edad >= 18 and sexo == "F":
    print("ACEPTADA")
elif nota >= 5 and edad >= 18 and sexo == "M":
    print("POSIBLE")
else:
    print("NO ACEPTADA")
