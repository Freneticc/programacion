"""programa que Lee dos números reales, con coma decimal, y muestra su cociente con dos decimales y coma decimal"""

numero1 = input("Escribe un numero")
numero2 = input("Escribe un numero")

try:

    entrada1 = int((numero1).replace(",", "."))
    entrada2 = int((numero2).replace(",", "."))

    resultado = entrada1 / entrada2

except ValueError:

    print("Escribe el numero con cifras porfavor")

except ZeroDivisionError:

    print("No se puede dividir entre 0")

else:

    print(f'El resultado es {resultado:.2f}'.replace(",", "."))

finally:

    print("Fin del programa")

