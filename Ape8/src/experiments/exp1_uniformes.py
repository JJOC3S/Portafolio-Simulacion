"""Algoritmo 1: Generar_Uniformes."""
from src.generators.uniform_generator import NumpyUniformGenerator
from src.analysis import statistics as st
from src.visualization import plots

TITULO = "1. Generación de variables aleatorias uniformes U(0,1)"


def ejecutar(config) -> dict:
    u = NumpyUniformGenerator(config.semilla).generate(config.n_muestras)
    res = {"n": len(u), "media": st.media(u), "varianza": st.varianza(u),
           "media_teorica": 0.5, "varianza_teorica": 1 / 12}
    print(f"N = {res['n']}")
    print(f"Media     = {res['media']:.5f}  (teórica 0.5)")
    print(f"Varianza  = {res['varianza']:.5f}  (teórica {1/12:.5f})")
    plots.hist_uniforme(u, config.bins, config.graficas_dir / "01_histograma_uniforme.png")
    return res
