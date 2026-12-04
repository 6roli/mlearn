# Contenido original y añadidos

## Parte 1

Las 40 celdas del notebook original se conservan en su orden y con su código y texto exactos. Se han añadido únicamente celdas separadas:

- Una nota inicial y una semilla para reproducir el barajado de NumPy.
- Una nota sobre la errata de impresión de priors_ en lugar de means_, sin cambiar la impresión original.
- Una nota sobre la media escalar de la función original de Mahalanobis; se conservan la función y sus salidas.
- Un apéndice identificado con las ejecuciones necesarias de SNR 0, -3 y -10 dB. La ejecución del cuerpo original es SNR 3 dB.
- Código separado para comparar las distancias cuadradas originales con el cálculo de la media por variable, sin sustituir la función original.

## Parte 2

Se conservan todas las explicaciones y las 21 celdas originales. Solo se cambia una línea de cada una de las celdas 20 y 21, señalada tanto en una nota anterior como en el propio código:

```diff
- h = .001 # step size in the mesh
+ h = .02 # CAMBIO AÑADIDO POR CODEX: solo resolución de dibujo; original .001
```

La malla controla el dibujo, no el entrenamiento ni las probabilidades de error. El resto del código de esas celdas se conserva.

Las demás incorporaciones son celdas independientes identificadas con AÑADIDO POR CODEX:

- Una nota inicial y la semilla de barajado.
- Una nota aclaratoria sobre la figura original que dibuja g_i=0; la figura original se conserva.
- Un apéndice con cuatro ejecuciones adicionales para Q7, Q9, Q11 y Q12. La ejecución original ya cubre Q6.
- Código con scipy.linalg.eigvals para Q10, añadido expresamente como pide el report.
- Notas sobre las etiquetas de clase, la evaluación TRAIN, la errata de referencias de Q8 y sigma[0] en Q12.

## PDF

Los PDF muestran TODO el Markdown original, incluidas descripciones, listas, enlaces y fórmulas. Se incluyen las celdas ejecutadas y todas sus salidas gráficas y numéricas. La normalización visual de títulos antiguos como #1 no modifica el contenido de los notebooks.
