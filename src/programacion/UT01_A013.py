"""Pide nombre, edad y tres notas, y muestra un saludo, la edad del
año que viene y la nota media."""

nombre = input("Nombre: ")
edad = int(input("Edad: "))

# Las notas pueden venir con coma decimal
nota_1 = float(input("Nota 1: ").replace(",", "."))
nota_2 = float(input("Nota 2: ").replace(",", "."))
nota_3 = float(input("Nota 3: ").replace(",", "."))

nota_media = (nota_1 + nota_2 + nota_3) / 3

print("Hola, ", nombre, ". El año que viene tendrás ", edad + 1, " años.", sep="")
print("Tu nota media es", nota_media)
