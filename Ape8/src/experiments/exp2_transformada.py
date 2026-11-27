"""Algoritmo 2: Transformada_Inversa."""
import numpy as np
from src.distributions.exponential import Exponential
from src.generators.uniform_generator import NumpyUniformGenerator
from src.sampling.inverse_transform import InverseTransformSampler

TITULO = "2. Aplicación de la Transformada Inversa (exponencial, λ = 0.5)"


def ejecutar(config) -> dict:
    dist = Exponential(lam=config.lambda_base)
    sampler = InverseTransformSampler(dist, NumpyUniformGenerator(config.semilla))
    x = sampler.sample(config.n_muestras)
    print("Primeros 10 valores generados:")
    print(np.round(x[:10], 4))
    print(f"Cantidad de datos generados: {len(x)}")
    return {"x": x, "dist": dist}
