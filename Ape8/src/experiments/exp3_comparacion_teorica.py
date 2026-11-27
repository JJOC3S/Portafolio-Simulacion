"""Algoritmo 3: Comparar_Distribuciones (histograma + curva teórica)."""
from src.visualization import plots
from src.experiments import exp2_transformada

TITULO = "3. Histograma y comparación con la densidad teórica"


def ejecutar(config) -> dict:
    datos = exp2_transformada.ejecutar(config)
    ruta = config.graficas_dir / "02_histograma_exponencial_vs_teorica.png"
    plots.hist_vs_teorica(datos["x"], datos["dist"], config.bins, ruta)
    print(f"Gráfica guardada en: {ruta}")
    return datos
