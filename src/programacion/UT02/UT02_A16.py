"""Calcula la nómina semanal de un trabajador."""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40
RETENCION = 15

horas = int(input("Horas trabajadas: "))

if horas > HORAS_ORDINARIAS:
    extra = horas - HORAS_ORDINARIAS
else:
    extra = 0

ordinarias = horas - extra
bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion

assert ordinarias + extra == horas, "Las horas no coinciden"
assert ordinarias <= HORAS_ORDINARIAS, "Las horas ordinarias superan la jornada"
assert neto <= bruto, "El neto no puede superar el bruto"

print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print(f"Bruto: {bruto:.2f} €".replace(".", ","))
print(f"Retención: {retencion:.2f} €".replace(".", ","))
print(f"Neto: {neto:.2f} €".replace(".", ","))

# Prueba con 45 horas y restando 1 al calcular las extras:
# Falla la segunda aserción: Las horas ordinarias superan la jornada.
# Con -O se omiten las aserciones: salen 41 ordinarias y 4 extra.
# Al quitar el -1 salen 40 ordinarias y 5 extra.

# a) Excepción: las horas negativas vienen del teclado.
# b) Aserción: la constante RETENCION está mal.
# c) Excepción: «cuarenta» no se puede convertir a entero.
# d) Aserción: la retención sale negativa por un error de cálculo.
# e) Excepción: el porcentaje introducido no es válido.
