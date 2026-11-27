# Práctica 08 — Generación de variables aleatorias mediante Transformada Inversa

Proyecto de la asignatura **Simulación** (Ciclo 5, Carrera de Computación, FEIRNNR – Universidad Nacional de Loja), correspondiente a la *Guía de Actividades Práctico-Experimentales Nro. 008*.

## Tabla de contenidos

1. [Descripción del proyecto](#1-descripción-del-proyecto)
2. [Tecnologías utilizadas](#2-tecnologías-utilizadas)
3. [Requisitos e instalación](#3-requisitos-e-instalación)
4. [Configuración y ejecución](#4-configuración-y-ejecución)
5. [Uso y funcionalidades](#5-uso-y-funcionalidades)
6. [Estructura del proyecto](#6-estructura-del-proyecto)
7. [Información adicional](#7-información-adicional)

---

## 1. Descripción del proyecto

**Tipo de aplicación:** aplicación de línea de comandos en Python (script de simulación estadística). No tiene interfaz gráfica, API, base de datos ni servicios externos.

**Propósito:** implementar el método de la **Transformada Inversa** para generar variables aleatorias con distribución exponencial a partir de variables uniformes U(0,1), y comparar la muestra obtenida con la distribución teórica.

**Fundamento:** si `U ~ U(0,1)` y `F` es la función de distribución acumulada deseada, entonces `X = F⁻¹(U)` sigue la distribución `F`. Para la exponencial:

```text
F(x)  = 1 − e^(−λx)
X     = −ln(1 − U) / λ
```

**Funcionalidades implementadas** (una por cada algoritmo de la guía):

| # | Funcionalidad | Resultado |
|---|---|---|
| 1 | Generación de 10 000 uniformes U(0,1), con media, varianza e histograma | Consola + PNG |
| 2 | Transformada Inversa para la exponencial (λ = 0.5): primeros 10 valores y cantidad de datos | Consola |
| 3 | Histograma de la muestra exponencial superpuesto a la densidad teórica | PNG |
| 4 | Media y varianza experimentales vs. teóricas, con error porcentual | Consola |
| 5 | Experimento con λ ∈ {0.5, 1.0, 2.0}: tabla comparativa y gráfica conjunta | CSV, TXT, PNG |

---

## 2. Tecnologías utilizadas

### Lenguaje

| Tecnología | Función en el proyecto |
|---|---|
| Python 3.10 o superior | Lenguaje único. Se exige 3.10+ porque el código usa anotaciones del tipo `int \| None` y `list[dict]` |

### Bibliotecas (ver [`requirements.txt`](requirements.txt))

| Biblioteca | Versión mínima | Función |
|---|---|---|
| NumPy | 1.24 | Generador pseudoaleatorio (`numpy.random.default_rng`), operaciones vectorizadas (`log`, `exp`, `mean`, `var`) |
| Matplotlib | 3.7 | Histogramas y curvas teóricas (backend `Agg`, solo guarda archivos PNG) |
| pandas | 2.0 | Construcción y exportación a CSV de la tabla comparativa |

### Herramientas de desarrollo

| Herramienta | Función |
|---|---|
| pytest | Ejecución de las pruebas de `tests/`. **No está en `requirements.txt`**; se instala aparte |

No se utilizan bases de datos, servicios externos ni infraestructura de despliegue.

---

## 3. Requisitos e instalación

### Requisitos previos

- Python **3.10 o superior**
- `pip`
- Git (solo si se obtiene el proyecto desde un repositorio)

### Obtener el proyecto

```bash
git clone <URL_DEL_REPOSITORIO>
cd practica08_transformada_inversa
```

Si se recibe como archivo ZIP, descomprimirlo y entrar al directorio `practica08_transformada_inversa`.

### Crear un entorno virtual (recomendado)

```bash
# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

```powershell
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

Para ejecutar las pruebas, instalar además:

```bash
pip install pytest
```

### Variables de entorno

El proyecto **no utiliza variables de entorno** ni archivos `.env`.

---

## 4. Configuración y ejecución

### Configuración

Todos los parámetros están centralizados en [`src/config.py`](src/config.py), en la clase `Config`:

| Parámetro | Valor por defecto | Descripción |
|---|---|---|
| `n_muestras` | `10000` | Tamaño de cada muestra |
| `semilla` | `42` | Semilla del generador (resultados reproducibles) |
| `lambda_base` | `0.5` | λ usado en los algoritmos 2, 3 y 4 |
| `lambdas` | `[0.5, 1.0, 2.0]` | Valores de λ del algoritmo 5 |
| `bins` | `50` | Número de barras de los histogramas |
| `output_dir` | `outputs/` | Carpeta de salida (gráficas en `graficas/`, tablas en `tablas/`) |

Para cambiar un parámetro, editar el valor por defecto en `Config` o pasar una instancia personalizada:

```python
from src.config import Config
from src.experiments.runner import ejecutar_todo

ejecutar_todo(Config(n_muestras=50_000, semilla=7))
```

### Ejecución

Desde la raíz del proyecto:

```bash
python main.py
```

El programa se ejecuta de principio a fin sin intervención del usuario y termina por sí solo. Las carpetas de salida se crean automáticamente si no existen.

### Pruebas

```bash
python -m pytest -q
```

---

## 5. Uso y funcionalidades

### Flujo de ejecución

`main.py` invoca `ejecutar_todo()` ([`src/experiments/runner.py`](src/experiments/runner.py)), que ejecuta en orden los experimentos 1, 3, 4 y 5. El experimento 2 se ejecuta dentro de los experimentos 3 y 4, porque ambos reutilizan su muestra.

### Salida en consola (valores con la configuración por defecto)

```text
1. Generación de variables aleatorias uniformes U(0,1)
N = 10000
Media     = 0.49712  (teórica 0.5)
Varianza  = 0.08307  (teórica 0.08333)

2. Aplicación de la Transformada Inversa (exponencial, λ = 0.5)
Primeros 10 valores generados:
[2.9741 1.1556 3.9123 2.3905 0.1978 7.4282 2.8638 3.0842 0.2742 1.1971]
Cantidad de datos generados: 10000

4. Comparación de medidas estadísticas (λ = 0.5)
Media     experimental = 1.9877 | teórica = 2.0000 | error = 0.614 %
Varianza  experimental = 4.0651 | teórica = 4.0000 | error = 1.628 %
```

### Archivos generados

| Archivo | Contenido |
|---|---|
| `outputs/graficas/01_histograma_uniforme.png` | Histograma de U(0,1) con la densidad teórica f(u)=1 |
| `outputs/graficas/02_histograma_exponencial_vs_teorica.png` | Histograma de la exponencial (λ=0.5) y su densidad teórica |
| `outputs/graficas/03_comparativa_lambdas.png` | Histogramas y densidades teóricas para λ = 0.5, 1.0 y 2.0 |
| `outputs/tablas/tabla_comparativa.csv` | Tabla de medias, varianzas y errores por λ |
| `outputs/tablas/tabla_comparativa.txt` | La misma tabla en texto plano |

### Resultados con la configuración por defecto

| λ | Media teórica | Media experimental | Varianza teórica | Varianza experimental |
|---|---|---|---|---|
| 0.5 | 2.00 | 1.9877 | 4.00 | 4.0651 |
| 1.0 | 1.00 | 0.9939 | 1.00 | 1.0163 |
| 2.0 | 0.50 | 0.4969 | 0.25 | 0.2541 |

> **Nota:** en el experimento 5 se reutiliza la misma muestra `U` para los tres valores de λ, por lo que la muestra para cada λ es la de λ=1 escalada (`X_λ = X_1/λ`). Por eso los errores porcentuales son idénticos en las tres filas (0.614 % en la media y 1.628 % en la varianza).

### Uso como biblioteca

Los componentes se pueden usar de forma independiente:

```python
from src.distributions.factory import DistributionFactory
from src.generators.uniform_generator import NumpyUniformGenerator
from src.sampling.inverse_transform import InverseTransformSampler

dist = DistributionFactory.create("exponencial", lam=2.0)
sampler = InverseTransformSampler(dist, NumpyUniformGenerator(semilla=1))
x = sampler.sample(1000)          # 1000 variables exponenciales con λ = 2
```

---

## 6. Estructura del proyecto

```text
practica08_transformada_inversa/
├── main.py                      # Punto de entrada
├── requirements.txt             # Dependencias (numpy, matplotlib, pandas)
├── README.md
├── src/
│   ├── config.py                # Clase Config con los parámetros
│   ├── core/                    # Abstracciones
│   │   ├── distribution.py      # Interfaz Distribution
│   │   ├── random_source.py     # Interfaz RandomSource
│   │   └── experiment.py        # Clase base Experiment
│   ├── generators/
│   │   └── uniform_generator.py # NumpyUniformGenerator
│   ├── distributions/
│   │   ├── exponential.py       # Exponential
│   │   └── factory.py           # DistributionFactory
│   ├── sampling/
│   │   └── inverse_transform.py # InverseTransformSampler
│   ├── analysis/
│   │   └── statistics.py        # Media, varianza, error porcentual, tabla
│   ├── visualization/
│   │   └── plots.py             # Funciones de graficación
│   └── experiments/
│       ├── exp1_uniformes.py
│       ├── exp2_transformada.py
│       ├── exp3_comparacion_teorica.py
│       ├── exp4_estadisticas.py
│       ├── exp5_lambdas.py
│       └── runner.py            # Ejecuta los experimentos en orden
├── tests/
│   └── test_inverse_transform.py
├── docs/
│   ├── informe_resultados.md
│   └── respuestas_preguntas_control.md
└── outputs/                     # Generado al ejecutar main.py
    ├── graficas/
    └── tablas/
```

### Arquitectura y patrones de diseño

| Patrón | Dónde | Función |
|---|---|---|
| Strategy | `core/distribution.py`, `distributions/exponential.py` | `InverseTransformSampler` funciona con cualquier clase que implemente `inverse_cdf`, `pdf`, `mean` y `variance` |
| Factory | `distributions/factory.py` | Crea distribuciones por nombre (`"exponencial"`); registro en el diccionario `_REGISTRO` |
| Template Method | `core/experiment.py` | `Experiment.run()` fija el flujo (crear carpetas, mostrar título, ejecutar); cada `expN_*.py` implementa `execute()` |

**Cómo agregar otra distribución:** crear una clase que herede de `Distribution` en `src/distributions/` y registrarla en `_REGISTRO` de `factory.py`. Nota: `plots.comparativa_lambdas` accede al atributo `lam`, por lo que esa gráfica en concreto es específica de la exponencial.

### Detalles de implementación

- `Exponential.inverse_cdf` calcula `-ln(1 − u)/λ`. Como el generador produce `u ∈ [0, 1)`, `1 − u ∈ (0, 1]` y el logaritmo nunca recibe 0.
- `Exponential` lanza `ValueError` si `λ ≤ 0`; `NumpyUniformGenerator.generate` lanza `ValueError` si `n ≤ 0`.
- La varianza experimental es la **muestral** (`ddof=1`).
- Matplotlib usa el backend `Agg`: las gráficas se guardan en disco y no se abren ventanas.

---

## 7. Información adicional

### Pruebas automatizadas

[`tests/test_inverse_transform.py`](tests/test_inverse_transform.py) contiene tres pruebas:

- Rechazo de `λ = 0` (`ValueError`).
- Comprobación de que `inverse_cdf` es la inversa de `F(x) = 1 − e^(−λx)`.
- Con 100 000 muestras, la media experimental queda a menos de 2 % de la teórica para λ = 0.5, 1.0 y 2.0.

### Documentación complementaria

- [`docs/informe_resultados.md`](docs/informe_resultados.md): resultados e interpretación.
- [`docs/respuestas_preguntas_control.md`](docs/respuestas_preguntas_control.md): respuestas a las preguntas de control de la guía.

### Limitaciones conocidas

- Solo está implementada la distribución exponencial.
- La guía menciona Java entre los materiales; este proyecto solo incluye la versión en Python.
- `pytest` no figura en `requirements.txt`.

### Créditos

Guía de la práctica elaborada por José O. Guamán Q. (docente de Simulación, UNL).

### Licencia

No se ha definido una licencia para este proyecto.