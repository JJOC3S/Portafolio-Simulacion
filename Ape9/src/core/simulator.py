from dataclasses import dataclass
import numpy as np
from src.distributions.base import DistributionStrategy


@dataclass
class SimulationResult:
    """Estructura de datos con los resultados de una corrida de simulación."""
    distribution_name: str
    n_candidates: int
    accepted_x: np.ndarray
    accepted_u: np.ndarray
    rejected_x: np.ndarray
    rejected_u: np.ndarray
    accepted_count: int
    rejected_count: int
    experimental_efficiency: float
    theoretical_efficiency: float
    error_diff: float


class VonNeumannSimulator:
    """Motor encargado de ejecutar el algoritmo de Aceptación-Rechazo de Von Neumann."""

    def __init__(self, seed: int = 42):
        self.rng = np.random.default_rng(seed)

    def run(self, strategy: DistributionStrategy, n_candidates: int) -> SimulationResult:
        # 5.1 y 5.2 Generar X y U uniformes en [0, 1]
        x_candidates = strategy.sample_proposal(n_candidates, self.rng)
        u_candidates = self.rng.uniform(0.0, 1.0, size=n_candidates)

        # 5.3, 5.4 y 5.5 Calcular razón R = f(X) / (M * g(X))
        fx = strategy.f(x_candidates)
        gx = strategy.g(x_candidates)
        ratio = fx / (strategy.M * gx)

        # 5.6 Criterio de aceptación: U <= R
        accepted_mask = u_candidates <= ratio

        accepted_x = x_candidates[accepted_mask]
        accepted_u = u_candidates[accepted_mask]
        rejected_x = x_candidates[~accepted_mask]
        rejected_u = u_candidates[~accepted_mask]

        accepted_count = int(np.sum(accepted_mask))
        rejected_count = n_candidates - accepted_count

        # 6. Calcular eficiencia experimental E = (NA / NG) * 100
        exp_eff = (accepted_count / n_candidates) * 100.0
        theo_eff = strategy.theoretical_efficiency

        return SimulationResult(
            distribution_name=strategy.name,
            n_candidates=n_candidates,
            accepted_x=accepted_x,
            accepted_u=accepted_u,
            rejected_x=rejected_x,
            rejected_u=rejected_u,
            accepted_count=accepted_count,
            rejected_count=rejected_count,
            experimental_efficiency=exp_eff,
            theoretical_efficiency=theo_eff,
            error_diff=abs(exp_eff - theo_eff),
        )
