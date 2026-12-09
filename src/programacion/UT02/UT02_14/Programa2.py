"""Predice el orden de los mensajes (2)."""

for caracter in "4x0":
    try:
        numero = int(caracter)
        print("Inverso de", numero, "=", 1 / numero)
    except ValueError:
        print(caracter, "no es una cifra")
    except ZeroDivisionError:
        print("El 0 no tiene inverso")
print("Fin")

# Predicción:
# Inverso de 4 = 0.25
# x no es una cifra
# El 0 no tiene inverso
# Fin

# Salida esperada: coincide con la predicción.