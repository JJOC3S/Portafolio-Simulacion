"""Algoritmo 5: Comparar_Valores_Lambda + tabla comparativa de resultados."""
from src.distributions.exponential import Exponential
from src.generators.uniform_generator import NumpyUniformGenerator
from src.sampling.inverse_transform import InverseTransformSampler
from src.analysis import statistics as st
from src.visualization import plots

TITULO = "5. Experimentación con diferentes valores de λ"


def ejecutar(config) -> dict:
    u = NumpyUniformGenerator(config.semilla).generate(config.n_muestras)  # mismos U para todos los λ
    filas, graficos = [], []
    for lam in config.lambdas:
        dist = Exponential(lam=lam)
        x = InverseTransformSampler(dist).transform(u)
        filas.append({"lambda": lam, **st.comparar(x, dist)})
        graficos.append((dist, x))
    tabla = st.tabla_comparativa(filas).round(4)
    print(tabla.to_string(index=False))
    tabla.to_csv(config.tablas_dir / "tabla_comparativa.csv", index=False)
    (config.tablas_dir / "tabla_comparativa.txt").write_text(tabla.to_string(index=False), encoding="utf-8")
    plots.comparativa_lambdas(graficos, config.bins, config.graficas_dir / "03_comparativa_lambdas.png")
    return {"tabla": tabla}
