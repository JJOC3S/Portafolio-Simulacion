from abc import ABC, abstractmethod
import numpy as np


class DistributionStrategy(ABC):
    """Interfaz base (Patrón Strategy) para definir distribuciones objetivo y propuesta."""

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    @abstractmethod
    def M(self) -> float:
        """Constante de acotamiento M = max(f(x) / g(x))."""
        pass

    @abstractmethod
    def f(self, x: np.ndarray) -> np.ndarray:
        """Función de densidad objetivo f(x) en [0, 1]."""
        pass

    @abstractmethod
    def g(self, x: np.ndarray) -> np.ndarray:
        """Función de densidad propuesta g(x) en [0, 1]."""
        pass

    def sample_proposal(self, n: int, rng: np.random.Generator) -> np.ndarray:
        """Genera n candidatos desde la distribución propuesta (Uniforme[0, 1])."""
        return rng.uniform(0.0, 1.0, size=n)

    @property
    def theoretical_efficiency(self) -> float:
        """Eficiencia teórica esperada en porcentaje: (1 / M) * 100."""
        return (1.0 / self.M) * 100.0
