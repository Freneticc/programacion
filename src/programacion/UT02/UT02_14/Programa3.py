"""Predice el orden de los mensajes (3)."""

texto = "12"
try:
    print("Inicio")
    total = texto + 5
    print("Total:", total)
except ValueError:
    print("Valor no válido")
finally:
    print("Bloque finally")
print("Fin del programa")

# Predicción:
# Inicio
# Bloque finally
# TypeError

# Salida esperada: coincide con la predicción.
# Se produce un TypeError que no está controlado.
# El finally se ejecuta igualmente.
# El programa termina antes del último print.