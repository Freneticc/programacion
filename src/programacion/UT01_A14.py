"""Programa que guarda concepto, variables y constantes, calcula base imponible y muestra"""
Concepto_p = "portatil"
Concepto_r = "Raton"
Concepto_m = "Monitor"

Ud_p: int = 1
Ud_r: int = 2
Ud_m: int = 2
IVA: float = 0.21
Precio_p: float = 849.00
Precio_r: float = 19.95
Precio_m: float = 189.90

importe_p: float = Precio_p * Ud_p
importe_r: float = Precio_r * Ud_r
importe_m: float = Precio_m * Ud_m
base_imponible: float = importe_p + importe_r + importe_m
iva = base_imponible * IVA
total = base_imponible + iva
europeo_p = f"{importe_p:_.2f}".replace(".", ",").replace("_", ".")
europeo_r = f"{importe_r:_.2f}".replace(".", ",").replace("_", ".")
europeo_m = f"{importe_m:_.2f}".replace(".", ",").replace("_", ".")
print(f"{'Producto':<12}{'Uds.':>10}{'Precio':>10}{'Importe':>10}")
print(f"{"-" * 42}")
print(f"{Concepto_p:<12}{Ud_p:>10}{Precio_p:>10.2f}{europeo_p:>10} €")
print(f"{Concepto_r:<12}{Ud_r:>10}{Precio_r:>10.2f}{europeo_r:>10} €")
print(f"{Concepto_m:<12}{Ud_m:>10}{Precio_m:>10.2f}{europeo_m:>10} €")
print(f"{"-" * 42}")
print(f"{'Base imponible':<32}{base_imponible:>10.2f} €")
print(f"{'Iva (21%)':<32}{iva:>10.2f} €")
print(f"{'Total':<32}{total:>10.2f} €")