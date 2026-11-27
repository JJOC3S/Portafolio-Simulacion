"""Muestreador por Transformada Inversa: X = F^{-1}(U). Recibe la distribución (Strategy)."""
import numpy as np
from src.core.distribution import Distribution
from src.core.random_source import RandomSource


class InverseTransformSampler:
    def __init__(self, distribution: Distribution, source: RandomSource | None = None):
        self.distribution = distribution
        self.source = source

    def sample(self, n: int) -> np.ndarray:
        if self.source is None:
            raise ValueError("Se requiere una fuente de números aleatorios para muestrear")
        return self.distribution.inverse_cdf(self.source.generate(n))

    def transform(self, u: np.ndarray) -> np.ndarray:
        """Transforma uniformes ya generados (permite reutilizar los mismos U con distintos λ)."""
        return self.distribution.inverse_cdf(u)
