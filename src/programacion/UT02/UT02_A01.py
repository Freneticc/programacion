"""Programa que dice que numero es el mayor, si es par o impar y si es multiplo de 5"""

num1 = int(input("Escriba el primer numero: "))
num2 = int(input("Escriba el segundo numero: "))
num3 = int(input("Escriba el tercer numero: "))

if num1 >= num2 and num1 >= num3:
    mayor = num1
    print(mayor, "Es el mayor")
elif num2 >= num1 and num2 >= num3:
    mayor = num2
    print(mayor, "Es el mayor")
else:
    mayor = num3
    print(mayor, "Es el mayor")

if mayor % 2 == 0:
    print(mayor, "Es par")
else:
    print(mayor, "Es impar")

if mayor % 5 == 0:
    print(mayor, "Es multiplo de 5")
else:
    print(mayor, "No es multiplo de 5")

    

