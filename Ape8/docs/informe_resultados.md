# Informe — Práctica 08: Transformada Inversa
Semilla = 42 · N = 10 000 · mismos U para los tres valores de λ.

## 1. Uniformes U(0,1)
Media = 0.49712 (teórica 0.5) · Varianza = 0.08307 (teórica 0.08333). Histograma: `outputs/graficas/01_histograma_uniforme.png`.

## 2–3. Exponencial (λ = 0.5)
Primeros 10 valores: 2.9741, 1.1556, 3.9123, 2.3905, 0.1978, 7.4282, 2.8638, 3.0842, 0.2742, 1.1971 (10 000 datos).
Histograma vs densidad teórica: `outputs/graficas/02_histograma_exponencial_vs_teorica.png`.

## 4–5. Tabla comparativa

| λ   | Media teórica | Media experimental | Varianza teórica | Varianza experimental | Error media | Error varianza |
|-----|---------------|--------------------|------------------|-----------------------|-------------|----------------|
| 0.5 | 2.00          | 1.9877             | 4.00             | 4.0651                | 0.61 %      | 1.63 %         |
| 1.0 | 1.00          | 0.9939             | 1.00             | 1.0163                | 0.61 %      | 1.63 %         |
| 2.0 | 0.50          | 0.4969             | 0.25             | 0.2541                | 0.61 %      | 1.63 %         |

Gráfica comparativa: `outputs/graficas/03_comparativa_lambdas.png`.

**Observación:** los errores porcentuales son idénticos para los tres λ porque se reutilizó la misma muestra U y
X_λ = X_1/λ (cambio de escala). Es una decisión deliberada para aislar el efecto de λ.

## Conclusiones
La Transformada Inversa reproduce la distribución exponencial con errores menores al 2 % para N = 10 000; las
diferencias respecto a la teoría son variabilidad muestral esperada. Al aumentar λ la distribución se concentra
más cerca de cero (media y varianza disminuyen).
