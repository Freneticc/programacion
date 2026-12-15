"""
programa que Simula un cajero con un saldo inicial de 100 € y un menú:
ingresar; 2, retirar; 3, consultar; 0, salir:
• Define la clase SaldoInsuficienteError, que deriva de Exception, e ImporteNoValidoError, que
deriva de ValueError, con su cadena de documentación.
• Importe cero o negativo: lanza ImporteNoValidoError. Retirada mayor que el saldo:
SaldoInsuficienteError. Con mensajes que expliquen el error.
• Captúralas en el bucle del menú, junto con el ValueError de un importe no numérico, con un mensaje
para cada una. Nunca debe terminar con una traza de error.
• Importes con coma decimal, mostrados con dos decimales y coma decimal.

"""


class SaldoInsuficienteError(Exception):
    """El saldo es insuficiente para realizar la operación."""


class ImporteNoValidoError(ValueError):
    """Importe no valido"""



Saldo_inicial = 100

opcion = ""     #Iniciamos opciom para poder usarlo en el while

while opcion != "0":

    print(f"1, ingresar 2, retirar 3, consultar 0, salir")

    opcion = input("Opcion: ")
    valida = False

    try:
        match opcion:

            case "1":

                ingresar = int(input("Cuanto quieres ingresar: ").replace(",", "."))

                if ingresar < 0 or ingresar == 0: #al ingresar un numero menor o igual a 0 salta el error

                    raise SaldoInsuficienteError("No se puede ingresar 0 o negativo")

                else:

                    Saldo_inicial = Saldo_inicial + ingresar
                    print("Saldo ingresado correctamente")

            case "2":

                retirar = int(input("Cuanto quieres retirar: ").replace(",", "."))

                if retirar > Saldo_inicial:

                    raise ImporteNoValidoError("No tienes suficiente saldo")

                else:

                    Saldo_inicial = Saldo_inicial - retirar
                    print("Dinero retirado correctamente")

            case "3":

                banco = Saldo_inicial 

                print(f"Usted cuenta con {banco:.2f}€")

            case "0":

                print("Gracias por usar el cajero")

                
    except SaldoInsuficienteError as error:

        print(error)

    except ImporteNoValidoError as error:

        print(error)

    except ValueError:

        print("Error el importe se escribe con cifras")

        







