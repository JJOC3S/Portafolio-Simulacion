"""Interfaz de la fuente de números uniformes (permite cambiar el generador sin tocar el resto)."""
from abc import ABC, abstractmethod
import numpy as np


class RandomSource(ABC):
    @abstractmethod
    def generate(self, n: int) -> np.ndarray:
        """Devuelve n números pseudoaleatorios uniformes en [0, 1)."""
