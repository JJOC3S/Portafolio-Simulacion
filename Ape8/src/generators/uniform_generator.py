"""Generador de uniformes U(0,1) basado en NumPy (PCG64) con semilla reproducible."""
import numpy as np
from src.core.random_source import RandomSource


class NumpyUniformGenerator(RandomSource):
    def __init__(self, semilla: int | None = None):
        self._rng = np.random.default_rng(semilla)

    def generate(self, n: int) -> np.ndarray:
        if n <= 0:
            raise ValueError("n debe ser un entero positivo")
        return self._rng.random(n)  # valores en [0, 1)
