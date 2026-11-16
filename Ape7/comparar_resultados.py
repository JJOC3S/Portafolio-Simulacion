"""
Practica 07 - Tabla combinada Python vs Java (Monte Carlo).

Ejecuta los dos programas y arma la tabla del informe:
    N | PI estimado | Error | Tiempo Python | Tiempo Java

Uso:
    python comparar_resultados.py

Antes puedes ejecutar cada programa por separado para ver su salida:
    python monte_carlo_pi.py
    java MonteCarloPi.java

Si `java` no esta en el PATH, el script lo busca en JAVA_HOME/JDK_HOME
o en "C:\\Program Files\\Java".
"""
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SALIDA_TABLA = AQUI / "tabla_combinada.txt"


def buscar_java():
    """Devuelve la ruta a java.exe (PATH, JAVA_HOME, JDK_HOME o Program Files)."""
    exe = shutil.which("java")
    if exe:
        return exe

    for var in ("JAVA_HOME", "JDK_HOME"):
        base = os.environ.get(var)
        if base:
            candidato = Path(base) / "bin" / "java.exe"
            if candidato.is_file():
                return str(candidato)

    for base in (Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Java",
                 Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Java",
                 Path(r"C:\Program Files\Eclipse Adoptium"),
                 Path(r"C:\Program Files\Microsoft")):
        if base.is_dir():
            encontrados = sorted(base.glob("*/bin/java.exe"), reverse=True)
            if encontrados:
                return str(encontrados[0])

    return "java"


def ejecutar(comando, cwd):
    """Ejecuta un comando y devuelve (codigo, stdout, stderr, tiempo_total_ms)."""
    t0 = time.perf_counter()
    proceso = subprocess.run(
        comando, cwd=str(cwd), capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )
    total_ms = (time.perf_counter() - t0) * 1000
    return proceso.returncode, proceso.stdout, proceso.stderr, total_ms


def parsear_tabla(salida):
    """Extrae {N: (Nc, pi, error, tiempo_ms)} de la primera tabla de resultados."""
    filas = {}
    for linea in salida.splitlines():
        if not linea.lstrip().startswith("|"):
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) != 5:
            continue
        n_txt, nc_txt, pi_txt, err_txt, tiempo_txt = celdas
        if not tiempo_txt.endswith("ms") or not nc_txt.isdigit():
            continue
        if not re.fullmatch(r"[\d\s,]+", n_txt):
            continue
        try:
            n = int(n_txt.replace(" ", "").replace(",", ""))
            filas[n] = (
                int(nc_txt),
                float(pi_txt),
                float(err_txt),
                float(tiempo_txt[:-2].strip()),
            )
        except ValueError:
            continue
    return filas


def fmt(n):
    return f"{n:,}".replace(",", " ")


def tabla(encabezados, filas, anchos):
    sep = "+" + "+".join("-" * (a + 2) for a in anchos) + "+"

    def linea(celdas):
        return "| " + " | ".join(str(c).center(a) for c, a in zip(celdas, anchos)) + " |"

    lineas = [sep, linea(encabezados), sep]
    lineas += [linea(f) for f in filas]
    lineas.append(sep)
    return "\n".join(lineas)


def main():
    if not (AQUI / "monte_carlo_pi.py").is_file():
        print("ERROR: no se encontro monte_carlo_pi.py en", AQUI)
        return 1
    if not (AQUI / "MonteCarloPi.java").is_file():
        print("ERROR: no se encontro MonteCarloPi.java en", AQUI)
        return 1

    java = buscar_java()

    print("Ejecutando Python...")
    rc_py, out_py, err_py, _ = ejecutar([sys.executable, "monte_carlo_pi.py"], AQUI)
    print("Ejecutando Java...  (%s)" % java)
    rc_java, out_java, err_java, _ = ejecutar([java, "MonteCarloPi.java"], AQUI)

    if rc_py != 0:
        print("\nERROR al ejecutar Python:")
        print(err_py or out_py)
        return rc_py
    if rc_java != 0:
        print("\nERROR al ejecutar Java:")
        print(err_java or out_java)
        return rc_java

    py = parsear_tabla(out_py)
    java_datos = parsear_tabla(out_java)
    if not py or not java_datos:
        print("\nERROR: no se pudieron leer las tablas de resultados.")
        return 1

    tamanos = sorted(set(py) & set(java_datos))
    filas = []
    for n in tamanos:
        nc, pi, err, t_py = py[n]
        nc_java, pi_java, err_java_val, t_java = java_datos[n]
        filas.append([
            fmt(n), nc, f"{pi:.6f}", f"{err:.6f}",
            f"{t_py:.2f} ms", f"{t_java:.2f} ms",
        ])

    encabezados = ["N", "Nc", "PI estimado", "Error absoluto",
                   "Tiempo Python", "Tiempo Java"]
    anchos = [11, 9, 12, 15, 15, 15]
    texto_tabla = tabla(encabezados, filas, anchos)

    nc_iguales = all(py[n][0] == java_datos[n][0] for n in tamanos)
    pi_iguales = all(abs(py[n][1] - java_datos[n][1]) < 1e-12 for n in tamanos)

    total_py = sum(py[n][3] for n in tamanos)
    total_java = sum(java_datos[n][3] for n in tamanos)
    veces = total_py / total_java if total_java else 0.0
    mejor = min(tamanos, key=lambda n: py[n][2])

    salida = []
    salida.append("=" * 90)
    salida.append(" TABLA COMBINADA - ESTIMACION DE PI CON MONTE CARLO (PYTHON vs JAVA)")
    salida.append("=" * 90)
    salida.append("")
    salida.append(texto_tabla)
    salida.append("")
    salida.append("VERIFICACION")
    salida.append(f"  Nc identicos en Python y Java: {'SI' if nc_iguales else 'NO'}")
    salida.append(f"  PI identico en Python y Java:  {'SI' if pi_iguales else 'NO'}")
    salida.append(f"  Mejor aproximacion: N = {fmt(mejor)} (error {py[mejor][2]:.6f})")
    salida.append(f"  Tiempo total Python: {total_py:.2f} ms | Java: {total_java:.2f} ms")
    salida.append(f"  Java fue {veces:.2f} veces mas rapido (suma de los 4 tamanos)")
    salida.append("")
    salida.append("NOTA: los tiempos varian en cada ejecucion; Nc y PI deben ser identicos.")
    salida.append("")

    texto = "\n".join(salida)
    print(texto)
    SALIDA_TABLA.write_text(texto, encoding="utf-8")
    print(f"Tabla guardada en: {SALIDA_TABLA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
