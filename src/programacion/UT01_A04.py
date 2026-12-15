"""Programa que Suma de los pares y vocales de un texto"""

#parte a

n = int(input("Escribe un numero"))

contador1 = 2

suma1 = 0
suma2 = 0

while contador1 <= n:
    suma1 += contador1
    contador1 += 2
    
    
    print(suma1)

for i in range (2, n + 1, 2):
    suma2 += i
    print(suma2)


#parte b

TEXTO = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"
contador2 = 0
texto = input("Escriba un texto: ")

for letra in texto:
    if letra in TEXTO:
        contador2 += 1
print(contador2)
