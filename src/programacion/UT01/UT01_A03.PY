minima = 12
maxima = 27
media = (minima + maxima) / 2
amplitud = maxima - minima
maxima = maxima + 3
amplitud = maxima - minima
print("Media:", media, "Amplitud:", amplitud)

# Tabla de traza
# Linea  minima  maxima  media  amplitud
#   1      12      -       -       -
#   2      12      27      -       -
#   3      12      27     19.5     -
#   4      12      27     19.5    15
#   5      12      30     19.5    15
#   6      12      30     19.5    18
#   7      12      30     19.5    18

# ¿Por que media no cambia al modificar maxima en la linea 5?
# Porque media se calculo en la linea 3 y su valor se guardo
# en la variable. Al cambiar maxima, media no se calcula
# otra vez, por lo que sigue valiendo 19.5.