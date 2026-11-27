"""Muestreador por Transformada Inversa: X = F^{-1}(U)."""
import numpy as np


class InverseTransformSampler:
    def __init__(self, distribution, source=None):
        self.distribution = distribution
        self.source = source

    def sample(self, n: int) -> np.ndarray:
        if self.source is None:
            raise ValueError("Se requiere una fuente de números aleatorios para muestrear")
        return self.distribution.inverse_cdf(self.source.generate(n))

    def transform(self, u: np.ndarray) -> np.ndarray:
        """Transforma uniformes ya generados (permite reutilizar los mismos U con distintos λ)."""
        return self.distribution.inverse_cdf(u)
