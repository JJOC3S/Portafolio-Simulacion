"""Configuración central de la práctica (único lugar donde se definen parámetros)."""
from dataclasses import dataclass, field
from pathlib import Path
from typing import List

ROOT_DIR = Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Config:
    n_muestras: int = 10_000          # Tamaño de muestra pedido en la guía
    semilla: int = 42                 # Reproducibilidad de los resultados
    lambda_base: float = 0.5          # λ del algoritmo 2 y 3
    lambdas: List[float] = field(default_factory=lambda: [0.5, 1.0, 2.0])
    bins: int = 50                    # Barras de los histogramas
    output_dir: Path = ROOT_DIR / "outputs"

    @property
    def graficas_dir(self) -> Path:
        return self.output_dir / "graficas"

    @property
    def tablas_dir(self) -> Path:
        return self.output_dir / "tablas"
