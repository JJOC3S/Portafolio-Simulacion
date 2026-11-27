"""Orquestador: ejecuta todos los experimentos en orden."""
from src.config import Config
from src.experiments.exp1_uniformes import UniformesExperiment
from src.experiments.exp3_comparacion_teorica import ComparacionTeoricaExperiment
from src.experiments.exp4_estadisticas import EstadisticasExperiment
from src.experiments.exp5_lambdas import LambdasExperiment

EXPERIMENTOS = [UniformesExperiment, ComparacionTeoricaExperiment,
                EstadisticasExperiment, LambdasExperiment]


def ejecutar_todo(config: Config | None = None) -> None:
    config = config or Config()
    for clase in EXPERIMENTOS:
        clase(config).run()
    print(f"\nResultados guardados en: {config.output_dir}")
