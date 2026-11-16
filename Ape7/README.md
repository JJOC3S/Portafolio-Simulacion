# Práctica 07 – Estimación de π con Monte Carlo

Dos programas independientes (sin compilar, sin .bat, sin librerías externas):

| Lenguaje | Archivo | Comando |
|---|---|---|
| Python 3.8+ | `monte_carlo_pi.py` | `python monte_carlo_pi.py` |
| Java (JDK 11+) | `MonteCarloPi.java` | `java MonteCarloPi.java` |

Ambos usan el generador SplitMix64 con semilla 42, así que Nc y π estimado son idénticos;
solo cambian los tiempos. Copia los tiempos de cada programa en la tabla comparativa del informe.

Tabla del informe:  N | π estimado | Error | Tiempo Python | Tiempo Java

## Ejecutar de uno en uno y comparar

Desde esta carpeta, en PowerShell:

```powershell
python monte_carlo_pi.py
java MonteCarloPi.java
python comparar_resultados.py
```

Si `java` no está en el PATH, usa la ruta del JDK instalado:

```powershell
& "C:\Program Files\Java\jdk-27.0.1.0.3\bin\java.exe" MonteCarloPi.java
```

`comparar_resultados.py` ejecuta ambos programas, arma la tabla combinada,
verifica que Nc y π sean idénticos y guarda el resultado en `tabla_combinada.txt`.
