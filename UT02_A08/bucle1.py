"""Pide la contraseña hasta que se escribe la correcta."""

CLAVE = "python26"
texto = input("Contraseña: ")
intentos = 0
while texto != CLAVE:
    print("Contraseña incorrecta")
    intentos += 1
    texto = input("contraseña: ")

print("Acceso concedido en el intento", intentos)