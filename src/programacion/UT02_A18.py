"""Muestra la temperatura mínima."""

# Tabla de traza del programa original:
# dia | temperatura | minima
#  1  |     12      |   0
#  2  |      9      |   0
#  3  |     15      |   0

# El error está en que minima empieza siendo 0.
# Si todas las temperaturas son positivas, nunca cambia.
# Para solucionarlo guardo siempre la temperatura del primer día.

dias = int(input("Número de días: "))

minima = 0
dia = 1

while dia <= dias:
    temperatura = float(input(f"Día {dia}: "))

    if dia == 1 or temperatura < minima:
        minima = temperatura

    dia += 1

print("Temperatura mínima:", minima)

# Caso de prueba 1:
# Temperaturas: -2, -5, 3
# Resultado original: -5
# Resultado corregido: -5
# Funciona en ambos programas.

# Caso de prueba 2:
# Temperaturas: 12, 9, 15
# Resultado original: 0
# Resultado corregido: 9
# Ahora funciona correctamente.