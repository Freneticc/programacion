"""Calcula la cuota mensual y los intereses totales de un préstamo con cuota constante (sistema francés)."""


capital = 12000     # euros
interes_anual = 4.5     # porcentaje (TIN)
anios = 5

interes_mensual = interes_anual / 100 / 12       # de % anual a tanto por uno mensual
numero_cuotas = anios * 12

# Fórmula de la cuota constante: C * i / (1 - (1 + i) ** -n)
cuota_mensual = capital * interes_mensual / (1 - (1 + interes_mensual) ** -numero_cuotas)
total_pagado = cuota_mensual * numero_cuotas
print(cuota_mensual)
print(total_pagado - capital)   # intereses totales


# Programa que calcula el area de un triangulo

# Actualiza los datos para una base y altura diferentes antes de utilizar el programa

base = 7    # cm

altura = 4  # cm

area = base * altura / 2 

print(area) # cm²