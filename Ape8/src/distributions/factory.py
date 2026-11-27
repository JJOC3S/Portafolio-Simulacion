"""Patrón Factory: crea distribuciones por nombre (fácil de extender con nuevas)."""
from src.core.distribution import Distribution
from src.distributions.exponential import Exponential

_REGISTRO = {"exponencial": Exponential}


class DistributionFactory:
    @staticmethod
    def create(nombre: str, **params) -> Distribution:
        try:
            clase = _REGISTRO[nombre.lower()]
        except KeyError:
            raise ValueError(f"Distribución '{nombre}' no registrada. Disponibles: {list(_REGISTRO)}")
        return clase(**params)
