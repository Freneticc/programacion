"""Programa que calcula la media de tres notas validadas."""


def leer_nota():
    """Pide una nota hasta que es válida y la devuelve."""
    
    valida = False

    while not valida:
        try:
            nota = float(input("Nota (0-10): ").replace(",", "."))

            if 0 <= nota <= 10:
                valida = True
            else:
                print("La nota debe estar entre 0 y 10.")

        except ValueError:
            print("Introduce un número válido.")

    return nota


nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

media = (nota1 + nota2 + nota3) / 3

print(f"Nota media: {media:.2f}".replace(".", ","))
