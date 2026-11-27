from src.distributions.models import LinearDistribution, QuadraticDistribution
from src.core.simulator import VonNeumannSimulator
from src.views.reporter import ConsoleAndPlotReporter
from src.controllers.simulation_controller import SimulationController


def main() -> None:
    # Tamaños de muestra solicitados en la Sección 6 de la guía
    sample_sizes = [1000, 5000, 10000]

    # Inicialización de componentes (Inyección de dependencias simple)
    simulator = VonNeumannSimulator(seed=2026)
    reporter = ConsoleAndPlotReporter(output_dir="output")
    controller = SimulationController(simulator=simulator, reporter=reporter)

    # 1. Simulación Principal: f(x) = 2x, M = 2, Eficiencia teórica = 50%
    linear_strategy = LinearDistribution()
    controller.run_experiment_batch(
        strategy=linear_strategy,
        sample_sizes=sample_sizes,
        prefix="principal_f_2x",
    )

    # 2. Actividad Complementaria: f(x) = 3x^2, M = 3, Eficiencia teórica = 33.33%
    quadratic_strategy = QuadraticDistribution()
    controller.run_experiment_batch(
        strategy=quadratic_strategy,
        sample_sizes=sample_sizes,
        prefix="complementaria_f_3x2",
    )

    print("Simulaciones finalizadas. Gráficas guardadas en la carpeta 'output/'.")


if __name__ == "__main__":
    main()
