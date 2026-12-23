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

# PARTE B
anio = int(input("Introduce un año: "))
es_bisiesto = (anio % 4 == 0 and anio % 100 != 0) or anio % 400 == 0

if es_bisiesto:
    print(f"{anio}: es bisiesto")
else:
    print(f"{anio}: no es bisiesto")