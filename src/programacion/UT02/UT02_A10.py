"""Números primos y suma de dígitos."""

# Parte A: mostrar los números primos desde 2 hasta n.
limite = int(input("Primos hasta: "))

for numero in range(2, limite + 1):
    es_primo = True
    for divisor in range(2, numero):
        if numero % divisor == 0:
            es_primo = False
    if es_primo:
        print(numero, end=" ")
print()

# Parte B: contar las cifras y sumar los dígitos.
numero = int(input("Número entero positivo: "))
original = numero
cifras = 0
suma = 0

while numero > 0:
    digito = numero % 10
    suma += digito
    cifras += 1
    numero = numero // 10

print(f"{original} tiene {cifras} cifras, que suman {suma}")
