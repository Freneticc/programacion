"""Muestra el intérprete y si es un entorno virtual."""

import sys

print("Intérprete:", sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)

# Prueba con el entorno virtual de prueba activado:
# python -m venv prueba
# prueba\Scripts\activate.bat
# python UT01_A04.py
# Resultado: aparece True y la ruta del Python de prueba.
#
# Después de desactivar el entorno:
# deactivate
# python UT01_A04.py
# Resultado: aparece False y la ruta del Python global.