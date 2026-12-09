"""Programa que calcula cuatro operaciones"""

num1 = float(input("Introduzca un numero: ").replace(",", "."))
operacion = input("Introduzca un simbolo de operacion (+ - x /)")
num2 = float(input("Introduzca otro numero: ").replace(",", "."))

match operacion:
    case "+":
        resultado = num1 + num2
        print(f"La suma de los numeros da: {resultado:.2f}")
    case "-":
        resultado = num1 - num2
        print(f"La resta de los numeros da: {resultado:.2f}")
    case "x":
        resultado = num1 * num2
        print(f"La multiplicacion de los numeros da: {resultado:.2f}")
    case "/":
        if num1 == 0 or num2 == 0:
            print("No se puede dividir entre 0")
        else:
            resultado = num1 / num2
            print(f"La division de los numeros da: {resultado:.2f}")
    case _:
        print("Resultado no valido", operacion)


