"""Parámetros por defecto y argumentos con nombre."""
def mensaje(texto: str, destinatario: str = "todos",
urgente: bool = False) -> str:
    """Devuelve el mensaje con destinatario y prioridad."""    
    prioridad = "[URGENTE] " if urgente else ""
    return f"{prioridad}Para {destinatario}: {texto}"


# Argumentos posicionales
print(mensaje("Mañana no hay clase"))
print(mensaje("Trae el portátil", "Lucía"))
# Argumento posicional y argumento con nombre
print(mensaje("Cambio de aula", urgente=True))
# Argumentos con nombre, en cualquier orden
print(mensaje(destinatario="Marcos", texto="¿Jugamos?"))
# Argumentos posicionales
print(mensaje("Examen el lunes", "1.º DAW", True))
print(mensaje("Examen el lunes", True))