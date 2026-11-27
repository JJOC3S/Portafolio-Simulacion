"""Interfaz Strategy: toda distribución sabe invertir su CDF y dar sus medidas teóricas."""
from abc import ABC, abstractmethod
import numpy as np


class Distribution(ABC):
    """Contrato que debe cumplir cualquier distribución soportada por la Transformada Inversa."""

    @property
    @abstractmethod
    def nombre(self) -> str: ...

    @abstractmethod
    def inverse_cdf(self, u: np.ndarray) -> np.ndarray:
        """F_X^{-1}(u): transforma uniformes U(0,1) en valores de la distribución."""

    @abstractmethod
    def pdf(self, x: np.ndarray) -> np.ndarray:
        """Función de densidad teórica f(x)."""

    @abstractmethod
    def mean(self) -> float:
        """Media teórica."""

    @abstractmethod
    def variance(self) -> float:
        """Varianza teórica."""
