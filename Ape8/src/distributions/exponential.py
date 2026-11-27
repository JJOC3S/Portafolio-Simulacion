"""Distribución exponencial: X = -ln(1 - U) / λ."""
import numpy as np
from src.core.distribution import Distribution


class Exponential(Distribution):
    def __init__(self, lam: float):
        if lam <= 0:
            raise ValueError("λ debe ser mayor que cero")
        self.lam = lam

    @property
    def nombre(self) -> str:
        return f"Exponencial(λ={self.lam})"

    def inverse_cdf(self, u: np.ndarray) -> np.ndarray:
        # u ∈ [0,1) => 1-u ∈ (0,1], el logaritmo nunca recibe 0
        return -np.log(1.0 - np.asarray(u)) / self.lam

    def pdf(self, x: np.ndarray) -> np.ndarray:
        x = np.asarray(x, dtype=float)
        return np.where(x >= 0, self.lam * np.exp(-self.lam * x), 0.0)

    def mean(self) -> float:
        return 1.0 / self.lam

    def variance(self) -> float:
        return 1.0 / self.lam ** 2
