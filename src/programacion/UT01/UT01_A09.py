"""programa que desglosa en horas minutos y segundos una cantidad de segundos"""

segundos_totales: int = 200000
dias: int = segundos_totales // 86400
horas: int = (segundos_totales % 86400) // 3600
minutos: int = (segundos_totales % 3600) // 60
segundos_sobrantes: float = segundos_totales % 60
print(segundos_totales, "son: ", dias, "d", horas, "h", minutos, "m", segundos_sobrantes,  )

#con segundos_totales siendo 59 daria 59 segundos
#con segundos_totales siendo 3600 daria 1 hora
#con segundos_totales siendo 86399 daria 23 horas 59 minutos y 59 segundos
