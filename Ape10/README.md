# Práctica 10 - Distribuciones de probabilidad

Simulación en Python con MVC y principio KISS (mantener el código sencillo). Genera 10 000 muestras de cada distribución mediante aceptación-rechazo, con semilla 2026.

## 1. Instalar los requisitos en Ubuntu

```bash
sudo apt update
sudo apt install -y git python3 python3-venv python3-pip python3-tk
```

## 2. Clonar desde Git

Reemplazar TU_USUARIO y TU_REPOSITORIO por los datos reales del repositorio.

```bash
cd ~
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
```

Entrar en la carpeta que contiene main.py si el proyecto está en una subcarpeta.

## 3. Instalar las dependencias

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 4. Ejecutar

```bash
python main.py
```

Pulsar Generar. Seleccionar una fila para ver su gráfica. Se pueden modificar la cantidad y la semilla desde la ventana.

Sin interfaz gráfica (valores predeterminados):

```bash
python main.py --sin-gui
```

## 5. Organización MVC

- `modelo.py`: define distribuciones, genera candidatos, acepta o rechaza y calcula estadísticas.
- `vista.py`: muestra la tabla, dibuja y guarda gráficas y exporta un CSV.
- `controlador.py`: recorre las nueve distribuciones y conecta modelo y vista.
- `main.py`: inicia el programa.
- `requirements.txt`: dependencias.
- `resultados/`: un CSV comparativo y nueve imágenes PNG.

## 6. Aceptación-rechazo

Se genera un candidato x de una propuesta g y un uniforme u entre 0 y 1. Se acepta x si u es menor que f(x)/(M*g(x)), donde M es una cota de la razón de densidades o masas. Se repite hasta reunir la cantidad solicitada. Se usan grupos de candidatos con NumPy para evitar lentitud. El modelo conserva las propuestas y semillas individuales de la versión original. Para Johnson SU, se acepta una normal latente y después se transforma. La aceptación teórica es 50 % excepto Beta(2,3), que tiene 56,25 %. La varianza experimental se calcula con divisor N (ddof=0).

Las gráficas continuas incluyen todas las muestras, incluso los valores extremos. Los resultados se reemplazan al ejecutar nuevamente. No se exportan CSV individuales para evitar archivos innecesarios.
