import os
from typing import List
import numpy as np
import matplotlib.pyplot as plt
from src.distributions.base import DistributionStrategy
from src.core.simulator import SimulationResult


class ConsoleAndPlotReporter:
    """Vista responsable de formatear tablas en consola y generar gráficas."""

    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def print_results_table(self, title: str, results: List[SimulationResult]) -> None:
        print("=" * 88)
        print(f"RESULTADOS: {title}")
        print("=" * 88)
        header = (
            f"{'Candidatos (N)':<16} | {'Aceptados':<12} | {'Rechazados':<12} | "
            f"{'Ef. Exp (%)':<13} | {'Ef. Teó (%)':<13} | {'Error (%)':<10}"
        )
        print(header)
        print("-" * 88)
        for r in results:
            print(
                f"{r.n_candidates:<16} | {r.accepted_count:<12} | {r.rejected_count:<12} | "
                f"{r.experimental_efficiency:<13.2f} | {r.theoretical_efficiency:<13.2f} | "
                f"{r.error_diff:<10.2f}"
            )
        print("=" * 88 + "\n")

    def plot_simulation(
        self,
        strategy: DistributionStrategy,
        result: SimulationResult,
        filename: str,
    ) -> str:
        """
        Genera una figura con dos subgráficos:
        1. Puntos aceptados vs rechazados bajo la envolvente M * g(x) y f(x).
        2. Histograma de densidad de los valores aceptados vs curva teórica f(x).
        """
        fig, axes = plt.subplots(1, 2, figsize=(13, 5))
        x_grid = np.linspace(0, 1, 300)
        f_grid = strategy.f(x_grid)
        mg_grid = strategy.M * strategy.g(x_grid)

        # Panel 1: Puntos aceptados y rechazados (escalando U por M*g(X) para visualizar bajo f(x))
        ax1 = axes[0]
        y_acc = result.accepted_u * strategy.M * strategy.g(result.accepted_x)
        y_rej = result.rejected_u * strategy.M * strategy.g(result.rejected_x)

        ax1.scatter(result.rejected_x, y_rej, color="#e74c3c", alpha=0.35, s=10, label=f"Rechazados ({result.rejected_count})")
        ax1.scatter(result.accepted_x, y_acc, color="#2ecc71", alpha=0.45, s=10, label=f"Aceptados ({result.accepted_count})")
        ax1.plot(x_grid, f_grid, color="#1f2d3d", linewidth=2.2, label="f(x) Objetivo")
        ax1.plot(x_grid, mg_grid, color="#34495e", linestyle="--", linewidth=1.5, label=f"M·g(x) = {strategy.M}")
        ax1.set_title(f"Aceptación vs Rechazo (N = {result.n_candidates})")
        ax1.set_xlabel("x")
        ax1.set_ylabel("Densidad / Altura")
        ax1.set_xlim(0, 1)
        ax1.set_ylim(0, strategy.M * 1.08)
        ax1.legend(loc="upper left", fontsize=8.5)
        ax1.grid(True, linestyle=":", alpha=0.6)

        # Panel 2: Histograma de muestras aceptadas vs Curva teórica f(x)
        ax2 = axes[1]
        ax2.hist(
            result.accepted_x,
            bins=25,
            density=True,
            color="#3498db",
            edgecolor="white",
            alpha=0.75,
            label="Histograma Muestras Aceptadas",
        )
        ax2.plot(x_grid, f_grid, color="#c0392b", linewidth=2.5, label="Curva Teórica f(x)")
        ax2.set_title(
            f"Ajuste a f(x) | Eficiencia: {result.experimental_efficiency:.2f}% "
            f"(Teórica: {result.theoretical_efficiency:.2f}%)"
        )
        ax2.set_xlabel("x")
        ax2.set_ylabel("Densidad de Probabilidad")
        ax2.set_xlim(0, 1)
        ax2.legend(loc="upper left", fontsize=8.5)
        ax2.grid(True, linestyle=":", alpha=0.6)

        fig.suptitle(f"{strategy.name} — Método de Von Neumann", fontsize=13, fontweight="bold")
        plt.tight_layout()

        filepath = os.path.join(self.output_dir, filename)
        plt.savefig(filepath, dpi=150)
        plt.close(fig)
        return filepath
