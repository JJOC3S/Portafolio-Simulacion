"""Algoritmo 2: Transformada_Inversa."""
import numpy as np
from src.core.experiment import Experiment
from src.distributions.factory import DistributionFactory
from src.generators.uniform_generator import NumpyUniformGenerator
from src.sampling.inverse_transform import InverseTransformSampler


class TransformadaInversaExperiment(Experiment):
    titulo = "2. Aplicación de la Transformada Inversa (exponencial, λ = 0.5)"

    def execute(self) -> dict:
        c = self.config
        dist = DistributionFactory.create("exponencial", lam=c.lambda_base)
        sampler = InverseTransformSampler(dist, NumpyUniformGenerator(c.semilla))
        x = sampler.sample(c.n_muestras)
        print("Primeros 10 valores generados:")
        print(np.round(x[:10], 4))
        print(f"Cantidad de datos generados: {len(x)}")
        return {"x": x, "dist": dist}
