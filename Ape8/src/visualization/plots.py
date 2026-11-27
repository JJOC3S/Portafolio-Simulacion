"""Funciones de graficación (separadas de la lógica de simulación)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from src.core.distribution import Distribution


def hist_uniforme(u: np.ndarray, bins: int, ruta: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(u, bins=bins, density=True, alpha=0.7, edgecolor="black", label="Muestra U")
    ax.axhline(1.0, color="red", lw=2, label="Densidad teórica U(0,1)")
    ax.set(title="Histograma de variables uniformes U(0,1)", xlabel="u", ylabel="Densidad")
    ax.legend(); fig.tight_layout(); fig.savefig(ruta, dpi=150); plt.close(fig)


def hist_vs_teorica(x: np.ndarray, dist: Distribution, bins: int, ruta: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(x, bins=bins, density=True, alpha=0.7, edgecolor="black", label="Muestra (Transformada Inversa)")
    xs = np.linspace(0, x.max(), 500)
    ax.plot(xs, dist.pdf(xs), "r-", lw=2, label="Densidad teórica")
    ax.set(title=f"Histograma vs densidad teórica — {dist.nombre}", xlabel="x", ylabel="Densidad")
    ax.legend(); fig.tight_layout(); fig.savefig(ruta, dpi=150); plt.close(fig)


def comparativa_lambdas(datos: list[tuple[Distribution, np.ndarray]], bins: int, ruta: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    colores = plt.cm.tab10.colors
    xmax = max(np.percentile(x, 99.5) for _, x in datos)
    xs = np.linspace(0, xmax, 500)
    for i, (dist, x) in enumerate(datos):
        axes[0].hist(x, bins=bins, range=(0, xmax), density=True, alpha=0.35,
                     color=colores[i], label=f"λ={dist.lam}")
        axes[1].plot(xs, dist.pdf(xs), color=colores[i], lw=2, label=f"λ={dist.lam}")
    axes[0].set(title="Histogramas empíricos", xlabel="x", ylabel="Densidad")
    axes[1].set(title="Densidades teóricas", xlabel="x", ylabel="f(x)")
    for ax in axes:
        ax.legend()
    fig.suptitle("Efecto del parámetro λ en la distribución exponencial")
    fig.tight_layout(); fig.savefig(ruta, dpi=150); plt.close(fig)
