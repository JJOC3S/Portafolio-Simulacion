"""Algoritmo 3: Comparar_Distribuciones (histograma + curva teórica)."""
from src.core.experiment import Experiment
from src.visualization import plots
from src.experiments.exp2_transformada import TransformadaInversaExperiment


class ComparacionTeoricaExperiment(Experiment):
    titulo = "3. Histograma y comparación con la densidad teórica"

    def execute(self) -> dict:
        c = self.config
        datos = TransformadaInversaExperiment(c).run()
        ruta = c.graficas_dir / "02_histograma_exponencial_vs_teorica.png"
        plots.hist_vs_teorica(datos["x"], datos["dist"], c.bins, ruta)
        print(f"Gráfica guardada en: {ruta}")
        return datos
