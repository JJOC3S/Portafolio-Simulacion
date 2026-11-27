# Simulación del Método de Aceptación-Rechazo de Von Neumann

Aplicación de consola y generación gráfica desarrollada en Python para implementar, ejecutar y analizar el **método de aceptación-rechazo de Von Neumann** en la generación de variables aleatorias continuas, correspondiente a la **Práctica Nro. 09** de la asignatura **Simulación** (Ciclo 5, Carrera de Computación — Universidad Nacional de Loja).

---

## Tabla de Contenidos

- [1. Descripción del proyecto](#1-descripción-del-proyecto)
- [2. Tecnologías utilizadas](#2-tecnologías-utilizadas)
- [3. Requisitos e instalación](#3-requisitos-e-instalación)
- [4. Configuración y ejecución](#4-configuración-y-ejecución)
- [5. Uso y funcionalidades](#5-uso-y-funcionalidades)
- [6. Estructura del proyecto](#6-estructura-del-proyecto)
- [7. Información adicional](#7-información-adicional)

---

## 1. Descripción del proyecto

- **Nombre del proyecto:** `practica_09_von_neumann`
- **Tipo de aplicación:** Aplicación CLI (interfaz de línea de comandos) con exportación automatizada de visualizaciones estáticas en formato `.png`.
- **Propósito principal:** Generar muestras de variables aleatorias que siguen una función de densidad objetivo $f(x)$ mediante una distribución propuesta uniforme $g(x) = 1$ en el intervalo $[0, 1]$, evaluando la eficiencia experimental frente a la eficiencia teórica.
- **Problema que resuelve:** Permite muestrear distribuciones de probabilidad continuas sin recurrir al método de la transformada inversa, acotando la densidad objetivo mediante una constante $M = \max_x(f(x)/g(x))$ y filtrando candidatos pseudoaleatorios mediante un criterio estocástico de aceptación-rechazo.
- **Objetivo general:** Implementar una arquitectura modular y extensible que ejecute experimentos estocásticos para distintos tamaños de muestra ($N \in \{1000, 5000, 10000\}$), cuantifique las tasas de aceptación/rechazo y genere gráficos comparativos de dispersión e histogramas de densidad.
- **Principales funcionalidades implementadas:**
  - Evaluación de la distribución principal $f(x) = 2x$ con constante $M = 2$ (eficiencia teórica del $50.00\%$).
  - Evaluación de la actividad complementaria $f(x) = 3x^2$ con constante $M = 3$ (eficiencia teórica del $33.33\%$).
  - Ejecución vectorizada del algoritmo de Von Neumann con generador pseudoaleatorio reproducible (`seed=2026`).
  - Impresión de tablas comparativas de rendimiento en consola (candidatos, aceptados, rechazados, eficiencia experimental, eficiencia teórica y error porcentual absoluto).
  - Exportación automática de figuras de doble panel (dispersión de puntos aceptados/rechazados bajo $M \cdot g(x)$ e histograma de densidad frente a la curva teórica $f(x)$) en el directorio `output/`.

---

## 2. Tecnologías utilizadas

### Lenguaje de programación
- **Python 3.x (verificado en entorno Python 3.10):** Lenguaje base utilizado para la definición de modelos matemáticos, lógica de simulación, orquestación y generación de reportes.

### Bibliotecas y dependencias principales (`requirements.txt`)
| Dependencia | Versión mínima | Función dentro del proyecto |
| :--- | :---: | :--- |
| **NumPy** (`numpy`) | `>=1.24.0` | Generación de números pseudoaleatorios uniformes (`np.random.default_rng`), operaciones vectorizadas sobre arreglos y cálculo de máscaras booleanas de aceptación. |
| **Matplotlib** (`matplotlib`) | `>=3.7.0` | Renderizado y exportación de gráficos estadísticos (diagramas de dispersión, curvas de densidad e histogramas normalizados) en `src/views/reporter.py`. |
| **SciPy** (`scipy`) | `>=1.10.0` | Declarada en `requirements.txt` conforme a las herramientas especificadas en la guía de práctica; actualmente no se importa directamente en los módulos fuente. |

### Biblioteca estándar de Python utilizada
- `abc` (`ABC`, `abstractmethod`): Definición de contratos abstractos para el patrón *Strategy*.
- `dataclasses` (`@dataclass`): Modelado estructurado de los resultados de simulación (`SimulationResult`).
- `os`: Gestión multiplataforma de rutas y creación automática de directorios de salida (`output/`).
- `typing` (`List`): Anotaciones de tipos estáticos en controladores y vistas.

> **Nota de arquitectura:** El proyecto no utiliza bases de datos, servidores web, servicios externos ni archivos de variables de entorno (`.env`). Todo el procesamiento se realiza en memoria y los resultados gráficos se persisten localmente en disco.

---

## 3. Requisitos e instalación

### Requisitos previos
- **Python 3.10** o superior instalado en el sistema.
- Gestor de paquetes **`pip`**.

### Procedimiento de instalación

1. **Ubíquese en el directorio raíz del proyecto** (descomprima previamente la carpeta del proyecto si lo obtuvo en formato `.zip`):
   ```bash
   cd practica_09_von_neumann
   ```

2. **(Opcional recomendado) Cree y active un entorno virtual:**
   - En Linux / macOS:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - En Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```

3. **Instale las dependencias requeridas:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 4. Configuración y ejecución

### Configuración del sistema
El proyecto no requiere archivos externos de configuración ni variables de entorno. Los parámetros experimentales se encuentran configurados directamente en el punto de entrada `main.py`:
- **Tamaños de muestra (`sample_sizes`):** `[1000, 5000, 10000]`.
- **Semilla del generador pseudoaleatorio (`seed`):** `2026` (instanciada en `VonNeumannSimulator(seed=2026)` para garantizar resultados deterministas y reproducibles).
- **Directorio de exportación (`output_dir`):** `"output"` (instanciado en `ConsoleAndPlotReporter(output_dir="output")`).

### Ejecución del programa
Desde la raíz del proyecto (`practica_09_von_neumann/`), ejecute:

```bash
python main.py
```

El proceso es síncrono, se ejecuta de principio a fin sin requerir intervención del usuario y finaliza automáticamente tras imprimir las tablas resumen y guardar las imágenes en `output/`.

---

## 5. Uso y funcionalidades

### Flujo de ejecución
Al ejecutar `python main.py`, el sistema realiza secuencialmente las siguientes operaciones:
1. Instancia el motor de simulación (`VonNeumannSimulator`), el generador de reportes (`ConsoleAndPlotReporter`) y el controlador (`SimulationController`) mediante inyección de dependencias.
2. Ejecuta el lote de simulaciones para `LinearDistribution` ($f(x) = 2x$, $g(x) = 1$, $M = 2$) con $N = 1000, 5000, 10000$.
3. Ejecuta el lote de simulaciones para `QuadraticDistribution` ($f(x) = 3x^2$, $g(x) = 1$, $M = 3$) con $N = 1000, 5000, 10000$.
4. Para cada corrida individual:
   - Genera $N$ candidatos $X \sim \text{Uniforme}(0, 1)$ y $N$ umbrales $U \sim \text{Uniforme}(0, 1)$.
   - Calcula la razón de aceptación $R = \frac{f(X)}{M \cdot g(X)}$.
   - Acepta los candidatos que cumplen $U \le R$ y descarta el resto.
   - Calcula la eficiencia experimental $E = \left(\frac{\text{Aceptados}}{N}\right) \times 100$ y la diferencia absoluta respecto a la eficiencia teórica $\left(\frac{1}{M}\right) \times 100$.
   - Exporta una gráfica `.png` con dos subgráficos: dispersión bidimensional de aceptación/rechazo e histograma de densidad comparado con la curva teórica $f(x)$.
5. Imprime en la salida estándar (`stdout`) una tabla comparativa por cada distribución evaluada.

### Ejemplo de salida en consola
Al ejecutar el comando `python main.py` con la configuración por defecto (`seed=2026`), la terminal muestra:

```text
========================================================================================
RESULTADOS: Distribución Principal: f(x) = 2x
========================================================================================
Candidatos (N)   | Aceptados    | Rechazados   | Ef. Exp (%)   | Ef. Teó (%)   | Error (%) 
----------------------------------------------------------------------------------------
1000             | 517          | 483          | 51.70         | 50.00         | 1.70      
5000             | 2527         | 2473         | 50.54         | 50.00         | 0.54      
10000            | 5041         | 4959         | 50.41         | 50.00         | 0.41      
========================================================================================

========================================================================================
RESULTADOS: Actividad Complementaria: f(x) = 3x²
========================================================================================
Candidatos (N)   | Aceptados    | Rechazados   | Ef. Exp (%)   | Ef. Teó (%)   | Error (%) 
----------------------------------------------------------------------------------------
1000             | 322          | 678          | 32.20         | 33.33         | 1.13      
5000             | 1619         | 3381         | 32.38         | 33.33         | 0.95      
10000            | 3378         | 6622         | 33.78         | 33.33         | 0.45      
========================================================================================

Simulaciones finalizadas. Gráficas guardadas en la carpeta 'output/'.
```

### Archivos gráficos generados (`output/`)
Tras la ejecución, se crean 6 archivos de imagen a 150 DPI:
- `output/principal_f_2x_N_1000.png`
- `output/principal_f_2x_N_5000.png`
- `output/principal_f_2x_N_10000.png`
- `output/complementaria_f_3x2_N_1000.png`
- `output/complementaria_f_3x2_N_5000.png`
- `output/complementaria_f_3x2_N_10000.png`

### Extensibilidad: agregar una nueva distribución
Gracias al patrón **Strategy**, para incorporar una nueva densidad objetivo en $[0, 1]$ basta con crear una subclase de `DistributionStrategy` en `src/distributions/models.py` implementando las propiedades `name` y `M`, junto con los métodos `f(x)` y `g(x)`, e invocar `controller.run_experiment_batch(...)` desde `main.py` sin modificar el motor de simulación.

---

## 6. Estructura del proyecto

```text
practica_09_von_neumann/
├── main.py                              # Punto de entrada e inyección de dependencias
├── requirements.txt                     # Lista de dependencias del entorno Python
├── README.md                            # Documentación principal del proyecto
├── docs/                                # Documentación técnica y académica complementaria
│   ├── ARQUITECTURA_Y_DISENO.md         # Justificación de patrones (Strategy y MVC ligero)
│   └── PREGUNTAS_DE_CONTROL.md          # Resolución teórica de la Sección 7 de la guía
├── output/                              # Directorio de salida para gráficas generadas (.png)
└── src/                                 # Código fuente modularizado
    ├── __init__.py                      # Inicializador del paquete raíz src
    ├── distributions/                   # Capa de modelos matemáticos (Patrón Strategy)
    │   ├── __init__.py                  # Inicializador del subpaquete distributions
    │   ├── base.py                      # Clase abstracta DistributionStrategy
    │   └── models.py                    # Clases LinearDistribution y QuadraticDistribution
    ├── core/                            # Capa de dominio / lógica de simulación
    │   ├── __init__.py                  # Inicializador del subpaquete core
    │   └── simulator.py                 # Dataclass SimulationResult y clase VonNeumannSimulator
    ├── views/                           # Capa de presentación y visualización
    │   ├── __init__.py                  # Inicializador del subpaquete views
    │   └── reporter.py                  # Clase ConsoleAndPlotReporter (tablas y gráficos)
    └── controllers/                     # Capa de coordinación de flujo
        ├── __init__.py                  # Inicializador del subpaquete controllers
        └── simulation_controller.py     # Clase SimulationController (orquestación por lotes)
```

### Responsabilidad de los módulos principales
- **`src/distributions/base.py`:** Define `DistributionStrategy`, interfaz abstracta que establece la firma de $f(x)$, $g(x)$, la constante $M$, el muestreo uniforme base (`sample_proposal`) y el cálculo de eficiencia teórica `(1.0 / self.M) * 100.0`.
- **`src/distributions/models.py`:** Implementa `LinearDistribution` ($f(x) = 2x, M = 2$) y `QuadraticDistribution` ($f(x) = 3x^2, M = 3$).
- **`src/core/simulator.py`:** Contiene `VonNeumannSimulator`, encargado de ejecutar el algoritmo de aceptación-rechazo de forma vectorizada y retornar el objeto de transferencia `SimulationResult` desacoplado de la interfaz de usuario.
- **`src/views/reporter.py`:** Implementa `ConsoleAndPlotReporter`, responsable de formatear las métricas tabulares en consola y renderizar las figuras comparativas con Matplotlib.
- **`src/controllers/simulation_controller.py`:** Implementa `SimulationController`, que coordina las iteraciones sobre la lista de tamaños de muestra $N$ y conecta el motor de simulación con el generador de reportes.

---

## 7. Información adicional

### Documentación interna complementaria
- **[Arquitectura y Diseño del Software](docs/ARQUITECTURA_Y_DISENO.md):** Detalla el uso del patrón *Strategy*, la separación de responsabilidades tipo MVC y la inyección de dependencias en `main.py`.
- **[Preguntas de Control](docs/PREGUNTAS_DE_CONTROL.md):** Contiene el sustento matemático y respuestas detalladas a las 8 preguntas teóricas planteadas en la guía de laboratorio.

### Notas técnicas y limitaciones conocidas
- **Corrección de dominio respecto al enunciado impreso:** En la guía impresa original figura el rango `0 <= x <= 7` por un error tipográfico en el dígito `1`. El código opera sobre el dominio matemáticamente válido $[0, 1]$ para garantizar que $\int_0^1 f(x)\,dx = 1$.
- **Pruebas automatizadas:** El proyecto no incluye una suite formal de pruebas unitarias (`pytest` / `unittest`); la verificación funcional se realiza mediante la ejecución determinista de `main.py` con semilla fija (`seed=2026`).
- **Sin interfaz interactiva:** Los tamaños de muestra y las estrategias a evaluar están definidos programáticamente en `main.py` y no se reciben mediante argumentos de línea de comandos (`argparse`).

### Créditos académicos
- **Institución:** Universidad Nacional de Loja (UNL) — Facultad de la Energía, las Industrias y los Recursos Naturales No Renovables (FEIRNNR), Carrera de Computación.
- **Asignatura:** Simulación — Práctica Nro. 09 (Docente: Ing. José O. Guamán Q.).