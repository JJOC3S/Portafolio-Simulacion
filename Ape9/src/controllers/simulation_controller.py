from typing import List
from src.distributions.base import DistributionStrategy
from src.core.simulator import VonNeumannSimulator, SimulationResult
from src.views.reporter import ConsoleAndPlotReporter


class SimulationController:
    """Controlador que orquesta los experimentos definidos en la guía."""

    def __init__(self, simulator: VonNeumannSimulator, reporter: ConsoleAndPlotReporter):
        self.simulator = simulator
        self.reporter = reporter

    def run_experiment_batch(
        self,
        strategy: DistributionStrategy,
        sample_sizes: List[int],
        prefix: str,
    ) -> List[SimulationResult]:
        results: List[SimulationResult] = []
        for n in sample_sizes:
            res = self.simulator.run(strategy, n)
            results.append(res)
            filename = f"{prefix}_N_{n}.png"
            self.reporter.plot_simulation(strategy, res, filename)

        self.reporter.print_results_table(strategy.name, results)
        return results
