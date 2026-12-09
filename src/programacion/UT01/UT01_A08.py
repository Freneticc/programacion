
# UT01_A08. Conversión de unidades con constantes

"""
Conversión de unidades de un "maratón"
Distancia en metros y millas
"""

# Constantes
METROS_POR_KILOMETRO = 1000
KILOMETROS_POR_MILLA = 1.609344

# Variable con la distancia del maratón
distancia_kilometros = 42.195

# Conversiones
distancia_metros = distancia_kilometros * METROS_POR_KILOMETRO
distancia_millas = distancia_kilometros / KILOMETROS_POR_MILLA

# Mostrar resultados
print("Metros:\t", distancia_metros)
print("Millas:\t", distancia_millas)

# Mostrar ruta como cadena raw
print(r"C:\DAW\ut01")
