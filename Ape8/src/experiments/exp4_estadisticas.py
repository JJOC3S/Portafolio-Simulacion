"""Algoritmo 4: Comparar_Estadisticas (λ base)."""
from src.core.experiment import Experiment
from src.analysis import statistics as st
from src.experiments.exp2_transformada import TransformadaInversaExperiment


class EstadisticasExperiment(Experiment):
    titulo = "4. Comparación de medidas estadísticas (λ = 0.5)"

    def execute(self) -> dict:
        datos = TransformadaInversaExperiment(self.config).execute()
        r = st.comparar(datos["x"], datos["dist"])
        print(f"Media     experimental = {r['media_experimental']:.4f} | teórica = {r['media_teorica']:.4f} | error = {r['error_media_%']:.3f} %")
        print(f"Varianza  experimental = {r['varianza_experimental']:.4f} | teórica = {r['varianza_teorica']:.4f} | error = {r['error_varianza_%']:.3f} %")
        return r
