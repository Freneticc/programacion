"""programa donde el usuario tiene que adivinar un numero del 1 al 100"""

import random

MAX_INTENTOS = 7

num = random.randint(1, 100)

contador = 0
numero = 0

while contador <= MAX_INTENTOS and numero != num:

    contador += 1

    numero = int(input("Escriba un numero del 1 al 100: "))

    if numero < num:
        print("El numero es mayor")
    else:
        print("El numero es menor")

    if numero == num:
        print("Has acertado!, el numero era: ", numero)

if numero != num:
    print("Has perdido! vuelve a intentarlo.")




