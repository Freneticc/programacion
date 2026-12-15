"""Muestra el menor divisor mayor que 1 de un número."""

numero = int(input("Número (mayor que 1): "))

divisor = 2

while divisor <= numero and numero % divisor != 0:

    divisor += 1

    if divisor <= numero:

        print("Menor divisor:", divisor)

    break