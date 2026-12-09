"""Programa que calcula el precio de una entrada al cine"""

PRECIO_GENERAL = 9
PRECIO_REDUCIDO = 6
SUPLEMENTOS = 1
DESCUENTO = 25

dia = input("Escribe un dia de la semana del 1 al 7: ")
edad = int(input("Escriba su edad: "))

if edad < 12 or edad > 64:
    precio = PRECIO_REDUCIDO
elif edad > 12 and edad < 64:
    precio = PRECIO_GENERAL
else:
    print("Datos no validos")

match dia:
    case "1" | "2" "4" | "5":
        precio_final = precio 
    case "3":
        p_descuento = precio * 25 / 100
        precio_final = precio - p_descuento
    case "6" | "7":
        precio_final = precio + SUPLEMENTOS
    case _:
        print("Datos no validos")

print(f"Su entrada cuesta: {precio_final:.2f} €".replace(".", ","))

