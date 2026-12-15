"""Presupuesto de vallado y césped de una parcela."""
largo_parcela: float = 32.5
ancho_parcela: float = 18
precio_vallado: float = 12.75
precio_cesped: float = 4.25

perimetro: float = 2 * (largo_parcela + ancho_parcela)
area: float = largo_parcela * ancho_parcela

coste_vallado: float = perimetro * precio_vallado
coste_cesped: float = area * precio_cesped
coste_total: float = coste_vallado + coste_cesped
print("Parcela de", largo_parcela, "x", ancho_parcela, "metros")
print("area de: ", area, "metros cuadrados")
print("perimetro de: ", perimetro, "metros")
print("Vallado:", coste_vallado, "euros")
print("Césped:", coste_cesped, "euros")
print("coste total", coste_total, "euros")