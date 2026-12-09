# Opciones válidas: 1, 2, 3, 4 y 0 para salir.
# Opciones no válidas: números fuera del menú, letras y vacío.
# Valores: positivos, negativos, cero, decimales con coma o punto y textos.

# Caso | Entradas   | Salida esperada           | Salida obtenida           | Correcto
# 1    | 1 y 42,195 | 42,20 km = 26,22 millas   | 42,20 km = 26,22 millas   | Sí
# 2    | 2 y 10     | 10,00 millas = 16,09 km   | 10,00 millas = 16,09 km   | Sí
# 3    | 3 y -40    | -40,00 °C = -40,00 °F     | -40,00 °C = -40,00 °F     | Sí
# 4    | 3 y 100    | 100,00 °C = 212,00 °F     | 100,00 °C = 212,00 °F     | Sí
# 5    | 4 y 32     | 32,00 °F = 0,00 °C        | 32,00 °F = 0,00 °C        | Sí
# 6    | 4 y 98.6   | 98,60 °F = 37,00 °C       | 98,60 °F = 37,00 °C       | Sí
# 7    | 1 y 0      | 0,00 km = 0,00 millas     | 0,00 km = 0,00 millas     | Sí
# 8    | 2 y -5     | -5,00 millas = -8,05 km   | -5,00 millas = -8,05 km   | Sí
# 9    | 5          | Opción no válida          | Opción no válida          | Sí
# 10   | a          | Opción no válida          | Opción no válida          | Sí
# 11   | vacío      | Opción no válida          | Opción no válida          | Sí
# 12   | 1 y hola   | Valor no válido           | Valor no válido           | Sí
# 13   | 0          | Fin del programa          | Fin del programa          | Sí

KM_A_MILLAS = 0.621371
opcion = ""

while opcion != "0":
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Grados Celsius a Fahrenheit")
    print("4. Grados Fahrenheit a Celsius")
    print("0. Salir")

    opcion = input("Opción: ")

    try:
        match opcion:
            case "1":
                kilometros = float(input("Kilómetros: ").replace(",", "."))
                millas = kilometros * KM_A_MILLAS
                print(f"{kilometros:.2f} km = {millas:.2f} millas".replace(".", ","))

            case "2":
                millas = float(input("Millas: ").replace(",", "."))
                kilometros = millas / KM_A_MILLAS
                print(f"{millas:.2f} millas = {kilometros:.2f} km".replace(".", ","))

            case "3":
                celsius = float(input("Grados Celsius: ").replace(",", "."))
                fahrenheit = celsius * 9 / 5 + 32
                print(f"{celsius:.2f} °C = {fahrenheit:.2f} °F".replace(".", ","))

            case "4":
                fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
                celsius = (fahrenheit - 32) * 5 / 9
                print(f"{fahrenheit:.2f} °F = {celsius:.2f} °C".replace(".", ","))

            case "0":
                print("Fin del programa")

            case _:
                print("Opción no válida")

    except ValueError:
        print("Valor no válido")
