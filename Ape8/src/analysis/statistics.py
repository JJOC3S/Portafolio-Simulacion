"""Medidas estadísticas experimentales y errores porcentuales."""
import numpy as np
import pandas as pd
from src.core.distribution import Distribution


def media(x: np.ndarray) -> float:
    return float(np.mean(x))


def varianza(x: np.ndarray) -> float:
    return float(np.var(x, ddof=1))  # varianza muestral (insesgada)


def error_porcentual(experimental: float, teorico: float) -> float:
    return abs(experimental - teorico) / abs(teorico) * 100.0


def comparar(x: np.ndarray, dist: Distribution) -> dict:
    me, ve = media(x), varianza(x)
    mt, vt = dist.mean(), dist.variance()
    return {
        "media_teorica": mt, "media_experimental": me,
        "varianza_teorica": vt, "varianza_experimental": ve,
        "error_media_%": error_porcentual(me, mt),
        "error_varianza_%": error_porcentual(ve, vt),
    }


def tabla_comparativa(filas: list[dict]) -> pd.DataFrame:
    return pd.DataFrame(filas)
