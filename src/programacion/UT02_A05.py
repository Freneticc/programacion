"""programa que Suma de números hasta un 0"""

n = int(input("Escribe varios numeros: "))

contador = 0
contador_positivos = 0
contador_negativos = 0
suma = 0

while n != 0:
    suma += n
    contador += 1

    if n >= 0:
        contador_positivos += 1
    else:
        contador_negativos += 1

    n = int(input("Continue: "))

    
print("La suma de los numeros es: ", suma)
print("La cantidad de numeros que ha introducido es: ", contador)
print("La cantidad de numeros positivos que ha introducido es: ", contador_positivos)
print("La cantidad de numeros negativos que ha introducido es: ", contador_negativos)


#Si lo primero que pones es 0 aparecen los prints todos indicando 0 porque el while no seguiria.