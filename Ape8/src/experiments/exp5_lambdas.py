"""Algoritmo 5: Comparar_Valores_Lambda + tabla comparativa de resultados."""
from src.core.experiment import Experiment
from src.distributions.factory import DistributionFactory
from src.generators.uniform_generator import NumpyUniformGenerator
from src.sampling.inverse_transform import InverseTransformSampler
from src.analysis import statistics as st
from src.visualization import plots


class LambdasExperiment(Experiment):
    titulo = "5. Experimentación con diferentes valores de λ"

    def execute(self) -> dict:
        c = self.config
        u = NumpyUniformGenerator(c.semilla).generate(c.n_muestras)  # mismos U para todos los λ
        filas, graficos = [], []
        for lam in c.lambdas:
            dist = DistributionFactory.create("exponencial", lam=lam)
            x = InverseTransformSampler(dist).transform(u)
            filas.append({"lambda": lam, **st.comparar(x, dist)})
            graficos.append((dist, x))
        tabla = st.tabla_comparativa(filas).round(4)
        print(tabla.to_string(index=False))
        tabla.to_csv(c.tablas_dir / "tabla_comparativa.csv", index=False)
        (c.tablas_dir / "tabla_comparativa.txt").write_text(tabla.to_string(index=False), encoding="utf-8")
        plots.comparativa_lambdas(graficos, c.bins, c.graficas_dir / "03_comparativa_lambdas.png")
        return {"tabla": tabla}
