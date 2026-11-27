# Arquitectura y Diseño del Software

Para evitar tener todo el código mezclado en un único script monolítico, el proyecto aplica una **Arquitectura en Capas (MVC simplificado)** combinada con el **Patrón Strategy**, manteniendo la solución limpia, modular y fácil de sustentar sin sobreingeniería.

## 1. Patrones de Diseño Utilizados

### A. Patrón Strategy (`src/distributions/`)
* **Problema:** La guía exige evaluar dos distribuciones distintas: la principal $f(x) = 2x$ ($M=2$) y la actividad complementaria $f(x) = 3x^2$ ($M=3$). Si se colocan condicionales `if/else` dentro del algoritmo, el código se vuelve rígido.
* **Solución:** Se define una interfaz abstracta `DistributionStrategy` (`base.py`) que establece el contrato matemático (`f(x)`, `g(x)`, `M`, `theoretical_efficiency`). Cada distribución concreta (`LinearDistribution` y `QuadraticDistribution` en `models.py`) encapsula sus propias fórmulas.
* **Beneficio:** Si el docente pide evaluar una tercera distribución en clase, basta con crear una nueva clase heredando de `DistributionStrategy` sin tocar una sola línea del motor de simulación.

### B. Separación de Responsabilidades / MVC Ligero (`core`, `views`, `controllers`)
* **Modelo / Dominio (`src/distributions/` y `src/core/simulator.py`):** Contiene únicamente la matemática y el algoritmo de Von Neumann. Devuelve un objeto estructurado (`SimulationResult`) con los datos puros, sin depender de `print()` ni de `matplotlib`.
* **Vista (`src/views/reporter.py`):** Se encarga exclusivamente de formatear las tablas de resultados para la terminal y dibujar las gráficas (dispersión de aceptados/rechazados + histograma ajustado a la curva teórica).
* **Controlador (`src/controllers/simulation_controller.py`):** Conecta el motor con la vista, ejecutando los lotes solicitados ($N = 1000, 5000, 10000$) y almacenando los gráficos en `output/`.

### C. Inyección de Dependencias en `main.py`
* En `main.py` se instancian el simulador (con semilla fija para reproducibilidad), el reportador y el controlador, inyectándolos explícitamente. Esto facilita las pruebas y evita variables globales ocultas.
