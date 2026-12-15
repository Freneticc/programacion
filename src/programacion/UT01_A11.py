# UT01_A11

print(int("15") + 5)
print(int(7.8))
print(int(-7.8))
print(float("2.50"))
print(str(3) * 3)
print(round(4.5))
print(round(5.5))
print(round(3.14159, 3))
print(True + True + 0.5)
print(bool("0"))
try:
    print(int("7.0"))
except ValueError as e:
    print("ValueError:", e)
try:
    print(float("1,5"))
except ValueError as e:
    print("ValueError:", e)

# PARTE A
# a) 20        d) 2.5        g) 6          j) True
# b) 7         e) "333"      h) 3.142      k) ValueError
# c) -7        f) 4          i) 2.5        l) ValueError
# (c: int trunca hacia 0; f y g: redondea al par más cercano)

# PARTE B
texto = input("Temperatura en °C: ")
celsius = float(texto.replace(",", "."))
print(celsius * 9 / 5 + 32)