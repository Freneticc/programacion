"""programa de Triángulo de asteriscos y tablas de multiplicar"""

#parte a

altura = int(input("Escriba la altura: "))

for fila in range(1, altura + 1):
    for _ in range(fila):
        print("*", end="")
    print()

#parte bs
for i in range (1, 11):
    print("Tabla del", i)
    for j in range(1, 11):
        resultado = i * j
        print(f"{i:2} x {j:2} = {resultado:3}")