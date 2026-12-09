"""Piedra, papel o tijera al mejor de cinco."""

import random

victorias_usuario = 0
victorias_ordenador = 0

while victorias_usuario < 3 and victorias_ordenador < 3:
    jugador = int(input("1. Piedra 2. Papel 3. Tijera: "))
    while jugador < 1 or jugador > 3:
        jugador = int(input("Elige 1, 2 o 3: "))

    ordenador = random.randint(1, 3)
    match ordenador:
        case 1:
            print("El ordenador saca piedra.")
        case 2:
            print("El ordenador saca papel.")
        case 3:
            print("El ordenador saca tijera.")

    if jugador == ordenador:
        print("Empate: se repite la partida.")
    elif ((jugador == 1 and ordenador == 3) or
          (jugador == 2 and ordenador == 1) or
          (jugador == 3 and ordenador == 2)):
        victorias_usuario += 1
        print("Ganas esta partida.")
    else:
        victorias_ordenador += 1
        print("Gana el ordenador.")

    print(f"Marcador (tú - ordenador): {victorias_usuario} - {victorias_ordenador}")

if victorias_usuario == 3:
    print("¡Has ganado la serie!")
else:
    print("¡El ordenador ha ganado la serie!")
