"""Programa que guarda matriculados y aprobados por grupo, calcula totales y porcentajes y los muestra"""
Grupo_d = "1.º DAW D"
Grupo_v = "1.º DAW V"
Grupo_a = "1.º ASIR"

Matriculados_d: int = 30
Matriculados_v: int = 28
Matriculados_a: int = 31

Aprobados_d: int = 24
Aprobados_v: int = 19
Aprobados_a: int = 27

Total_matriculados: int = Matriculados_d + Matriculados_v + Matriculados_a
Total_aprobados: int = Aprobados_d + Aprobados_v + Aprobados_a

porcentaje_d: float = Aprobados_d / Matriculados_d * 100
porcentaje_v: float = Aprobados_v / Matriculados_v * 100
porcentaje_a: float = Aprobados_a / Matriculados_a * 100
porcentaje_t: float = Total_aprobados / Total_matriculados * 100

europeo_d = f"{porcentaje_d:.1f}".replace(".", ",") + " %"
europeo_v = f"{porcentaje_v:.1f}".replace(".", ",") + " %"
europeo_a = f"{porcentaje_a:.1f}".replace(".", ",") + " %"
europeo_t = f"{porcentaje_t:.1f}".replace(".", ",") + " %"

print(f"{'Grupo':<10}{'Matriculados':>14}{'Aprobados':>12}{'Porcentaje':>13}")
print("-" * 49)
print(f"{Grupo_d:<10}{Matriculados_d:>14}{Aprobados_d:>12}{europeo_d:>13}")
print(f"{Grupo_v:<10}{Matriculados_v:>14}{Aprobados_v:>12}{europeo_v:>13}")
print(f"{Grupo_a:<10}{Matriculados_a:>14}{Aprobados_a:>12}{europeo_a:>13}")
print("-" * 49)
print(f"{'Total':<10}{Total_matriculados:>14}{Total_aprobados:>12}{europeo_t:>13}")