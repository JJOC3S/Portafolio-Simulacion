"""
Practica 07 - Estimacion de PI con Monte Carlo (version Python).
Ejecutar:  python monte_carlo_pi.py
Solo usa la libreria estandar.

Usa el generador SplitMix64 implementado a mano, identico al de MonteCarloPi.java,
para que con la misma semilla ambos lenguajes generen la MISMA secuencia.
"""
import math
import time

SEED = 42
TAMANOS = [1_000, 10_000, 100_000, 1_000_000]
MASK = (1 << 64) - 1


def monte_carlo(n, seed):
    """Devuelve (Nc, pi_estimado)."""
    estado = seed
    nc = 0
    for _ in range(n):
        coords = []
        for _ in range(2):
            estado = (estado + 0x9E3779B97F4A7C15) & MASK
            z = estado
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
            z ^= z >> 31
            coords.append((z >> 11) * 2.0 ** -53)
        if coords[0] ** 2 + coords[1] ** 2 <= 1.0:
            nc += 1
    return nc, 4.0 * nc / n


def tabla(encabezados, filas, anchos):
    sep = "+" + "+".join("-" * (a + 2) for a in anchos) + "+"
    def linea(celdas):
        return "| " + " | ".join(str(c).center(a) for c, a in zip(celdas, anchos)) + " |"
    print(sep)
    print(linea(encabezados))
    print(sep)
    for f in filas:
        print(linea(f))
    print(sep)


def fmt(n):
    return f"{n:,}".replace(",", " ")


def main():
    print("=" * 74)
    print(" PRACTICA 07 - ESTIMACION DE PI CON MONTE CARLO (PYTHON)")
    print(f" Semilla = {SEED}  |  PI real = {math.pi:.12f}")
    print("=" * 74)

    resultados = []
    for n in TAMANOS:
        t0 = time.perf_counter()
        nc, pi = monte_carlo(n, SEED)
        ms = (time.perf_counter() - t0) * 1000
        resultados.append((n, nc, pi, abs(pi - math.pi), ms))

    print("\nTABLA DE RESULTADOS\n")
    tabla(["N", "Nc", "PI estimado", "Error absoluto", "Tiempo Python"],
          [[fmt(n), nc, f"{pi:.6f}", f"{err:.6f}", f"{ms:.2f} ms"]
           for n, nc, pi, err, ms in resultados],
          [11, 9, 12, 15, 15])

    print("\nANALISIS CON VARIAS SEMILLAS (10 ejecuciones por tamano)\n")
    filas = []
    for n in TAMANOS[:3]:
        errores = [abs(monte_carlo(n, s)[1] - math.pi) for s in range(1, 11)]
        teorico = 4 * math.sqrt((math.pi / 4) * (1 - math.pi / 4)) / math.sqrt(n)
        filas.append([fmt(n), f"{sum(errores) / 10:.6f}", f"{min(errores):.6f}",
                      f"{max(errores):.6f}", f"{teorico:.6f}"])
    tabla(["N", "Error medio", "Error minimo", "Error maximo", "Desv. teorica"],
          filas, [11, 12, 13, 13, 14])

    mejor = min(resultados, key=lambda r: r[3])
    print("\nCONCLUSIONES (segun los datos de esta ejecucion)\n")
    print(f" 1. Mejor aproximacion con N = {fmt(mejor[0])}: PI ~ {mejor[2]:.6f} (error {mejor[3]:.6f}).")
    print(" 2. El error baja aprox. como 1/sqrt(N): 100 veces mas puntos => ~10 veces menos error,")
    print("    pero en una ejecucion puntual no esta garantizado (ver tabla de semillas).")
    print(" 3. El tiempo crece casi linealmente con N: mas precision = mayor costo computacional.")
    print(" 4. Compara Nc y PI con la salida de MonteCarloPi.java: deben ser identicos.\n")


if __name__ == "__main__":
    main()
