import numpy as np
import pytest
from src.distributions.exponential import Exponential
from src.distributions.factory import DistributionFactory
from src.generators.uniform_generator import NumpyUniformGenerator
from src.sampling.inverse_transform import InverseTransformSampler


def test_lambda_invalido():
    with pytest.raises(ValueError):
        Exponential(0)


def test_inversa_es_inversa_de_cdf():
    d = Exponential(2.0)
    u = np.array([0.1, 0.5, 0.9])
    x = d.inverse_cdf(u)
    assert np.allclose(1 - np.exp(-2.0 * x), u)


def test_medias_cercanas():
    for lam in (0.5, 1.0, 2.0):
        d = DistributionFactory.create("exponencial", lam=lam)
        x = InverseTransformSampler(d, NumpyUniformGenerator(1)).sample(100_000)
        assert abs(x.mean() - d.mean()) / d.mean() < 0.02
