# Preguntas de control

1. **¿Por qué generar primero uniformes?**
   Porque si X tiene CDF F, entonces F(X) ~ U(0,1); al invertir, F⁻¹(U) tiene distribución F. La uniforme U(0,1) es la
   materia prima universal, fácil de producir de forma eficiente y reproducible con un PRNG.

2. **Relación entre la CDF y su inversa.**
   La CDF F(x) = P(X ≤ x) lleva valores de x a probabilidades en [0,1]; la inversa F⁻¹(u) hace lo contrario (cuantil):
   dada una probabilidad u devuelve el x con F(x) = u.

3. **¿Por qué la exponencial se concentra cerca de 0?**
   Su densidad f(x) = λe^(−λx) es máxima en x = 0 y decrece de forma monótona. Además, X = −ln(1−U)/λ: como U es
   uniforme, la mayoría de valores de 1−U no son muy pequeños, por lo que −ln(1−U) es pequeño con mayor frecuencia;
   los valores grandes requieren que U esté muy cerca de 1 (evento poco probable).

4. **¿Qué pasa con media y varianza al aumentar λ?**
   Ambas disminuyen: E[X] = 1/λ y Var(X) = 1/λ². Con λ = 0.5, 1 y 2 las medias son 2, 1 y 0.5 y las varianzas 4, 1 y 0.25.

5. **¿Por qué difieren lo experimental y lo teórico?**
   Por la variabilidad muestral: con N finito la media y la varianza muestrales son estimaciones aleatorias; el error
   decrece aproximadamente como 1/√N. También influye que el PRNG es determinista (pseudoaleatorio).

6. **Ventajas frente a la generación directa.**
   Es un método general (sirve para cualquier distribución con inversa conocida), exacto (no aproximado), usa un solo U
   por valor (eficiente), es reproducible con semilla, y permite técnicas de reducción de varianza (variables comunes).

7. **Situaciones reales de la exponencial.**
   Tiempo entre llegadas de clientes a una caja o de llamadas a un call center, tiempo entre peticiones a un servidor
   web, tiempo de vida de componentes electrónicos con tasa de falla constante, tiempo entre desintegraciones
   radiactivas, tiempo de espera de un bus con llegadas aleatorias.
