"""Comprueba la instalación de Python y del IDE."""

import platform
import sys

print("Versión de Python:", platform.python_version())
print("Intérprete:", sys.executable)
print("Sistema:", platform.system(), platform.release())


# Versión de Python: 3.14.7
# Intérprete: C:\Users\luisj\Desktop\mi_proyecto\.venv\Scripts\python.exe
# Sistema: Windows 11
# (.venv) PS C:\Users\luisj\Desktop\mi_proyecto> python UT01_A02.py
# Versión de Python: 3.14.7
# Intérprete: C:\Users\luisj\Desktop\mi_proyecto\.venv\Scripts\python.exe
# Sistema: Windows 11
# (.venv) PS C:\Users\luisj\Desktop\mi_proyecto> 

#Sí, se ha utilizado el mismo intérprete de Python en las dos ejecuciones, porque ambas utilizan el mismo entorno virtual del proyecto (.venv). Por eso, el programa se ejecuta con la misma versión de Python y las mismas dependencias.
#Fin del ejercicio