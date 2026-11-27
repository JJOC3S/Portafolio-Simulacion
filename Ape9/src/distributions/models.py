import numpy as np
from .base import DistributionStrategy


class LinearDistribution(DistributionStrategy):
    """
    Distribución Principal (Sección 5.1 de la Guía):
    f(x) = 2x, g(x) = 1 en [0, 1], M = 2, Eficiencia teórica = 50%.
    Nota: En la guía impresa el OCR muestra '0 <= x <= 7' por error tipográfico de '1',
    ya que integral_0^1 2x dx = 1 y el algoritmo indica generar X entre 0 y 1.
    """

    @property
    def name(self) -> str:
        return "Distribución Principal: f(x) = 2x"

    @property
    def M(self) -> float:
        return 2.0

    def f(self, x: np.ndarray) -> np.ndarray:
        return 2.0 * x

    def g(self, x: np.ndarray) -> np.ndarray:
        return np.ones_like(x)


class QuadraticDistribution(DistributionStrategy):
    """
    Actividad Complementaria (Sección 5.1 de la Guía):
    f(x) = 3x^2, g(x) = 1 en [0, 1], M = 3, Eficiencia teórica = 33.33%.
    """

    @property
    def name(self) -> str:
        return "Actividad Complementaria: f(x) = 3x²"

    @property
    def M(self) -> float:
        return 3.0

    def f(self, x: np.ndarray) -> np.ndarray:
        return 3.0 * (x ** 2)

    def g(self, x: np.ndarray) -> np.ndarray:
        return np.ones_like(x)
