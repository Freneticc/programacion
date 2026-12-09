"""Predice el orden de los mensajes (1)."""

for divisor in range(2, -1, -1):
    try:
        print("Dividiendo entre", divisor)
        resultado = 10 // divisor
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    else:
        print("Resultado:", resultado)
    finally:
        print("Fin del intento")

# Predicción:
# Dividiendo entre 2
# Resultado: 5
# Fin del intento
# Dividiendo entre 1
# Resultado: 10
# Fin del intento
# Dividiendo entre 0
# No se puede dividir entre 0
# Fin del intento

# Salida esperada: coincide con la predicción.