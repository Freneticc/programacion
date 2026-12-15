# UT01_A10

# PARTE A
# a) ** -> * -> +            : 5 + 3*4 = 17
# b) () -> ** -> *           : 8 * 4 = 32
# c) // -> * -> % -> +       : 3*5 + 2 = 17
# d) - unario -> // y %      : -3 y 3
# e) comparaciones -> not -> or : False or True = True
# f) encadenada              : (4 > 2) and (2 > 1) = True
# g) Unicode 'c'(99) < 'C'(67) : False
# h) comparaciones -> and -> or : cortocircuito, 1/0 no se evalúa = True
# i) 2 ** -1                 : 0.5

print(5 + 3 * 2 ** 2)
print((5 + 3) * 2 ** 2)
print(17 // 5 * 5 + 17 % 5)
print(-9 // 4, -9 % 4)
print(not 3 > 2 or 1 == 1.0)
print(4 > 2 > 1)
print("casa" < "Casa")
print(3 > 2 and "a" in "hola" or 1 / 0 > 0)
print(2 ** -1)

# PARTE B
anio = 2024
es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(anio, es_bisiesto)

anio = 2000
es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(anio, es_bisiesto)

anio = 1900
es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(anio, es_bisiesto)

anio = 2026
es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0
print(anio, es_bisiesto)