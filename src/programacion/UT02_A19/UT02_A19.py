"""Convierte unidades de longitud y temperatura.

Convierte kilómetros y millas, y grados Celsius y Fahrenheit, en ambos sentidos.
Elige una opción e introduce un número con coma o punto decimal. Pulsa 0 para salir.
1 km equivale a 0,621371 millas. Para pasar de °C a °F, multiplica por 9/5 y suma 32.
"""

KM_A_MILLAS = 0.621371

if __name__ == "__main__":
    opcion = ""

    # La opción 0 termina el bucle.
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
                    # Dividir deshace la conversión a millas.
                    kilometros = millas / KM_A_MILLAS
                    print(f"{millas:.2f} millas = {kilometros:.2f} km".replace(".", ","))

                case "3":
                    celsius = float(input("Grados Celsius: ").replace(",", "."))
                    fahrenheit = celsius * 9 / 5 + 32
                    print(f"{celsius:.2f} °C = {fahrenheit:.2f} °F".replace(".", ","))

                case "4":
                    fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
                    # Deshago primero la suma de 32.
                    celsius = (fahrenheit - 32) * 5 / 9
                    print(f"{fahrenheit:.2f} °F = {celsius:.2f} °C".replace(".", ","))

                case "0":
                    print("Fin del programa")

                case _:
                    print("Opción no válida")

        # Si el valor no es un número, vuelvo al menú.
        except ValueError:
            print("Valor no válido")
