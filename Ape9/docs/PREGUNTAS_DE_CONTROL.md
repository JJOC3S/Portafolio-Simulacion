# Respuestas a las Preguntas de Control (Sección 7)

1. **¿Cuál es el fundamento matemático del método de aceptación-rechazo de Von Neumann?**  
   Se basa en el teorema fundamental de la simulación y en la geometría de áreas bajo curvas de densidad. Si deseamos generar muestras de una función de densidad objetivo $f(x)$ difícil de integrar o invertir, podemos generar puntos uniformes en el área bidimensional bajo una función envolvente $M \cdot g(x)$ (donde $f(x) \le M \cdot g(x)$ para todo $x$) y aceptar únicamente aquellos puntos cuya coordenada vertical caiga por debajo de $f(x)$. La proyección horizontal ($X$) de los puntos aceptados sigue exactamente la distribución $f(x)$.

2. **¿Por qué es necesario utilizar una constante $M$ para aplicar este método?**  
   Porque una función de densidad propuesta $g(x)$ también integra a $1$, por lo que en ciertas regiones $f(x)$ puede ser mayor que $g(x)$. Multiplicar $g(x)$ por $M = \max_x \left(rac{f(x)}{g(x)}ight)$ garantiza que la curva envolvente $M \cdot g(x)$ cubra por completo a $f(x)$ en todo su dominio ($f(x) \le M \cdot g(x)$), asegurando que la probabilidad de aceptación $R = rac{f(X)}{M \cdot g(X)}$ nunca supere $1$.

3. **¿Qué representa la variable aleatoria uniforme $U$ en el algoritmo?**  
   $U \sim 	ext{Uniforme}(0, 1)$ actúa como un umbral aleatorio de decisión vertical. Al multiplicarse implícitamente por la altura de la envolvente $M \cdot g(X)$, ubica un punto aleatorio en el eje vertical entre $0$ y $M \cdot g(X)$ para decidir si cae dentro del área de $f(X)$ ($U \le R$) o en la región sobrante entre $f(X)$ y $M \cdot g(X)$.

4. **¿Por qué algunos candidatos generados son rechazados?**  
   Porque la distribución propuesta $g(x)$ genera candidatos con mayor frecuencia en zonas donde la distribución objetivo $f(x)$ tiene baja probabilidad (por ejemplo, cerca de $x = 0$ cuando $f(x) = 2x$ y $g(x) = 1$). El rechazo corrige ese exceso de muestras en las zonas de baja densidad para moldear la muestra final exactamente a la forma de $f(x)$.

5. **¿Qué relación existe entre la constante $M$ y la eficiencia del algoritmo?**  
   La eficiencia teórica es inversamente proporcional a $M$:
   $$	ext{Eficiencia Teórica} = rac{1}{M} 	imes 100\%$$
   A mayor valor de $M$, mayor es el área vacía entre $M \cdot g(x)$ y $f(x)$, lo que provoca más rechazos y menor eficiencia (por ejemplo, con $M=2$ la eficiencia es $50\%$, mientras que con $M=3$ baja a $33.33\%$).

6. **¿Qué consecuencias tiene seleccionar una distribución propuesta muy diferente de la distribución objetivo?**  
   Si $g(x)$ tiene una forma muy distinta a $f(x)$, el cociente $f(x)/g(x)$ alcanzará valores muy altos en alguna región, disparando el valor de $M$. Como consecuencia, la eficiencia cae drásticamente, se desperdicia tiempo de cómputo generando candidatos que casi siempre son rechazados y se requieren muchísimas iteraciones para obtener pocas muestras válidas.

7. **¿Qué sucede con la precisión de los resultados cuando se incrementa el número de muestras?**  
   Por la Ley de los Grandes Números, al aumentar $N$ ($1000 	o 5000 	o 10000$), la tasa experimental de aceptación converge hacia la eficiencia teórica ($50\%$ o $33.33\%$) y el histograma empírico de los valores aceptados se ajusta con mucha mayor suavidad y precisión a la curva teórica $f(x)$.

8. **¿En qué situaciones resulta conveniente utilizar aceptación-rechazo en lugar del método de la transformada inversa?**  
   Resulta conveniente cuando la función de distribución acumulada $F(x) = \int_{-\infty}^x f(t)\,dt$ no tiene una solución analítica cerrada o su función inversa $F^{-1}(u)$ es extremadamente costosa o imposible de despejar algebraicamente (como ocurre en la distribución normal, gamma, beta o densidades truncadas complejas).
