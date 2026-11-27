"""Orquestador: ejecuta todos los experimentos en orden."""
from src.config import Config
from src.experiments import exp1_uniformes, exp3_comparacion_teorica
from src.experiments import exp4_estadisticas, exp5_lambdas

EXPERIMENTOS = [exp1_uniformes, exp3_comparacion_teorica,
                exp4_estadisticas, exp5_lambdas]


def ejecutar_todo(config: Config | None = None) -> None:
    config = config or Config()
    config.graficas_dir.mkdir(parents=True, exist_ok=True)
    config.tablas_dir.mkdir(parents=True, exist_ok=True)
    for modulo in EXPERIMENTOS:
        print(f"\n{'=' * 70}\n{modulo.TITULO}\n{'=' * 70}")
        modulo.ejecutar(config)
        print("-> Experimento finalizado.")
    print(f"\nResultados guardados en: {config.output_dir}")
