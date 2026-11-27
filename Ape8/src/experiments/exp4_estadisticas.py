"""Algoritmo 4: Comparar_Estadisticas (λ base)."""
from src.analysis import statistics as st
from src.experiments import exp2_transformada

TITULO = "4. Comparación de medidas estadísticas (λ = 0.5)"


def ejecutar(config) -> dict:
    datos = exp2_transformada.ejecutar(config)
    r = st.comparar(datos["x"], datos["dist"])
    print(f"Media     experimental = {r['media_experimental']:.4f} | teórica = {r['media_teorica']:.4f} | error = {r['error_media_%']:.3f} %")
    print(f"Varianza  experimental = {r['varianza_experimental']:.4f} | teórica = {r['varianza_teorica']:.4f} | error = {r['error_varianza_%']:.3f} %")
    return r
