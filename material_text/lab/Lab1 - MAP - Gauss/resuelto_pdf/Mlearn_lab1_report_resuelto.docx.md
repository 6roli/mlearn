# Mlearn_lab1_report_resuelto.docx

MACHINE LEARNING FROM DATA

Report: Lab Session 1 – MAP and Gaussian data

Classification criteria based on maximizing posterior probability

Names:

Instructions

Handling your work:

Answer the questions in this document with the name Mlearn_Lab1_report.doc

Respuestas y resultados de las ejecuciones de Lab1

Las respuestas se basan en los notebooks ejecutados incluidos en esta carpeta. LC corresponde a LDA y QC a QDA. Parte 1: métricas sobre test independiente. Parte 2: métricas sobre entrenamiento, como en el notebook original. Semilla de generación y barajado: 5. Se dejan los nombres en blanco para que los complete el alumno.

Código modificado: véanse los bloques CAMBIO y AÑADIDO en los PDF y el archivo CAMBIOS.md. Se han añadido los autovalores de Q10 y los casos solicitados; se corrige la media por variable de Mahalanobis y la visualización de las fronteras multiclase LDA.

Questions

Q1: Derive the expression for the eigenvalues of the matrix  as a function of the parameters  and .

Para C = (σ²/2) [[1, ρ], [ρ, 1]], los autovalores son σ²(1 + ρ)/2 y σ²(1 − ρ)/2. Se obtienen anulando el determinante característico.

Los autovectores asociados son (1, 1)/√2 y (1, −1)/√2. La matriz es semidefinida positiva si |ρ| ≤ 1 y definida positiva si σ² > 0 y |ρ| < 1. En el código, sigma[k] representa σ² de la clase k, no su desviación típica. Las longitudes de los semiejes de una elipse de igual densidad son proporcionales a la raíz cuadrada de los autovalores.

Q2. Create a table including error probabilities obtained by the linear classifier (LC) and error probabilities obtained by the quadratic classifier (QC), for each SNR value on the test set. Discuss the results.

La tabla original se completa abajo con probabilidades empíricas de error en test (2000 muestras en cada ejecución). El error aumenta al reducir la SNR: LDA pasa de 0,95 % a 28,90 % y QDA de 1,00 % a 29,25 %. Con más ruido, las clases se solapan más.

Ambas clases comparten la misma covarianza isotrópica; la regla MAP poblacional es lineal y LDA se ajusta al modelo generador. QDA estima dos covarianzas y no ofrece una ventaja sistemática aquí. Las diferencias de unas pocas muestras son compatibles con la variación muestral; se ha ejecutado una semilla, sin intervalos de confianza ni comparación estadística entre modelos.

|  | 3 dB | 0 dB | -3 dB | -10 dB |
| LC | 0.0095 (0.95 %) | 0.0425 (4.25 %) | 0.1110 (11.10 %) | 0.2890 (28.90 %) |
| QC | 0.0100 (1.00 %) | 0.0425 (4.25 %) | 0.1110 (11.10 %) | 0.2925 (29.25 %) |

Q3. Include in the report the confusion matrices obtained for SNR=-10db and SNR=-3dB and the two classifiers on the test set. Discuss the results.

Filas: clase real 0 y 1. Columnas: clase predicha 0 y 1. Cada fila suma 1000. A −3 dB los dos modelos aciertan 1778 de 2000 muestras y cometen 222 errores. A −10 dB LDA comete 578 errores y QDA 585. El aumento de los elementos fuera de la diagonal muestra el mayor solapamiento al bajar la SNR. Los errores de las dos clases son de magnitud similar, coherente con priors iguales y medias simétricas.

|  | -3 dB | -10 dB |
| LC |  881   119 /  103   897 |  708   292 /  286   714 |
| QC |  881   119 /  103   897 |  702   298 /  287   713 |

Q4. Include in the report the ROC curves obtained for SNR=-10db and SNR=-3dB and the two classifiers on the test set. Discuss the results.

Las figuras en los huecos originales muestran las ROC de test, con clase positiva 1. A −3 dB: AUC LDA = 0,957424 y AUC QDA = 0,957379. A −10 dB: AUC LDA = 0,785035 y AUC QDA = 0,783575. Las curvas se acercan a la diagonal al disminuir la SNR; el poder de discriminación empeora. Los dos modelos tienen un comportamiento casi idéntico. El AUC resume todos los umbrales; el error de Q2 corresponde a la decisión por defecto del modelo.

|  | -3 dB | -10 dB |
| LC |  |  |
| QC |  |  |

Q5. Compute the Mahalanobis distance between the two classes on the test set for SNR= 3, 0, -3,-10 dB. Compare the results. Explain why the result differs depending on the order of the parameters.

Se sigue la cantidad calculada por el notebook: promedio, sobre las muestras de una clase, de su distancia de Mahalanobis CUADRADA respecto de la media y covarianza muestrales de la otra clase. Se estiman estos parámetros en el test siguiendo el código suministrado; este apartado es descriptivo y no interviene en el entrenamiento de los clasificadores. Se corrige np.mean(data) por np.mean(data, axis=0). No se toma raíz cuadrada.

| SNR dB | D² 0 → 1 | D² 1 → 0 | Referencia poblacional |
| 3 | 26.479284 | 26.823923 | 26.943148 |
| 0 | 14.805439 | 15.055336 | 15.000000 |
| -3 | 8.933290 | 9.137836 | 9.014247 |
| -10 | 4.171129 | 4.343121 | 4.200000 |

Las distancias disminuyen al bajar la SNR porque la separación entre clases, medida en unidades de ruido, se reduce. Con parámetros poblacionales compartidos, el promedio esperado vale d + ΔμᵀC⁻¹Δμ = 3 + 12·10^(SNRdB/10). El término 3 procede de la dispersión interna de la clase; no se trata solo de la distancia entre sus medias.

El orden importa porque A → B usa SB y μB, mientras B → A usa SA y μA. Las covarianzas estimadas no coinciden exactamente aunque las poblacionales sí; por eso se obtienen valores distintos. La distancia de Mahalanobis entre dos centroides con UNA covarianza común sí sería simétrica. Las diapositivas escriben una suma; el notebook usa su promedio. Para la suma, multiplicar los resultados por 1000.

Para contrastar con la ejecución literal del original, estos son sus resultados con la media escalar, antes de la corrección. No son los valores corregidos de la tabla anterior:

| SNR dB | Original 0 → 1 | Original 1 → 0 |
| 3 | 26.462715 | 26.825707 |
| 0 | 14.791812 | 15.055740 |
| -3 | 8.921746 | 9.137265 |
| -10 | 4.162378 | 4.341241 |

QPSK and covariances of all classes identical but arbitrary (case 2)

Q6. Include the scatter plot, decision boundary, confusion matrices and error probabilities obtained using the linear classifier (LC) and the quadratic classifier (QC) for = 0. Compare the metrics for the two classifiers and discuss the results.

Se usa SNR = 10 dB y ρ = 0 en las cuatro clases. σ² = 0,05 y C = 0,025 I. Los autovalores son iguales y los grupos son aproximadamente circulares. LDA y QDA cometen respectivamente 9 y 8 errores. La diferencia de una muestra no demuestra superioridad: el modelo poblacional tiene covarianza común, por lo que sus fronteras óptimas son lineales. QDA introduce pequeñas diferencias por estimación independiente de las covarianzas.

Errores TRAIN: LDA = 0.00225 (0.225 %); QDA = 0.00200 (0.200 %). Muestra: 4000 puntos, 1000 por clase. Filas de las matrices: clase real 1 a 4; columnas: clase predicha 1 a 4.

| Clase real | LDA predicciones 1 2 3 4 | QDA predicciones 1 2 3 4 |
| 1 | 999  0  1  0 | 999  0  1  0 |
| 2 | 0  1000  0  0 | 0  1000  0  0 |
| 3 | 4  0  995  1 | 3  0  996  1 |
| 4 | 0  2  1  997 | 0  2  1  997 |

Distribución de las muestras

Regiones y fronteras LDA

Regiones y fronteras QDA

Q7. Repeat the previous analysis (Q6) for = 0,5. Compare the metrics for the two classifiers and discuss the results.

Se usa SNR = 10 dB y ρ = 0,5 para todas las clases. C = [[0,025, 0,0125], [0,0125, 0,025]], con autovalores 0,0375 y 0,0125. Las nubes son elipses con eje mayor en la dirección (1, 1), y razón de semiejes √3. Los dos modelos clasifican correctamente las 4000 muestras de entrenamiento. El error empírico cero no implica que el error poblacional o en futuros datos sea cero.

Errores TRAIN: LDA = 0.00000 (0.000 %); QDA = 0.00000 (0.000 %). Muestra: 4000 puntos, 1000 por clase. Filas de las matrices: clase real 1 a 4; columnas: clase predicha 1 a 4.

| Clase real | LDA predicciones 1 2 3 4 | QDA predicciones 1 2 3 4 |
| 1 | 1000  0  0  0 | 1000  0  0  0 |
| 2 | 0  1000  0  0 | 0  1000  0  0 |
| 3 | 0  0  1000  0 | 0  0  1000  0 |
| 4 | 0  0  0  1000 | 0  0  0  1000 |

Distribución de las muestras

Regiones y fronteras LDA

Regiones y fronteras QDA

Q8. Compare and discuss the results obtained in Q8 and Q9

El Word dice «Q8 y Q9», una referencia circular. Se interpreta como Q6 y Q7 porque así lo indica la guía. Se compara SNR = 10 dB y la misma cantidad de datos, cambiando ρ de 0 a 0,5.

La traza de C permanece en 0,05, pero sus autovalores pasan de (0,025, 0,025) a (0,0125, 0,0375): el ruido se redistribuye entre direcciones y las nubes pasan de círculos a elipses. En esta realización, los errores bajan de 0,225 % / 0,200 % a 0 % / 0 % para LDA / QDA. Con covarianza común, LDA puede aprovechar la correlación mediante la distancia de Mahalanobis; QDA no necesita covarianzas distintas en la población. La mejora observada depende de la geometría de las medias respecto de las elipses y no significa que toda correlación reduzca siempre el error.

QPSK and different covariance matrices (case 3)

Q9. Include the error probabilities obtained using the linear classifier (LC) and the quadratic classifier (QC) for SNR = +5 dB and +10 dB. Compare the metrics for the two classifiers and discuss the results.

Caso 3: ro = [0,5; 0; −0,5; 0,8]. Cada clase tiene una covarianza distinta. La tabla original se rellena con errores TRAIN. A 5 dB, LDA comete 251 errores y QDA 236; a 10 dB, LDA comete 6 y QDA 2. El aumento de SNR reduce el solapamiento. QDA dispone de una covarianza por clase, compatible con el generador de datos, y mejora el error observado. LDA impone una covarianza común y no representa todas las orientaciones. Los resultados son de entrenamiento y no bastan para cuantificar la ventaja en datos nuevos.

|  | 5 dB | 10 dB |
| LC | 0.06275 (6.275 %) | 0.00150 (0.150 %) |
| QC | 0.05900 (5.900 %) | 0.00050 (0.050 %) |

Q10. Complete the table with the theoretical eigenvalues using the formula obtained when answering Q1, and the eigenvalues computed using the sample data covariance matrices. Add the code to compute the eigenvalues of each covariance matrix;  use scipy.linalg.eigvals  (for just one SNR value)

Se elige SNR = 10 dB para el caso 3 sin multiplicar sigma. La energía media es 0,5 y σ² = 0,5/10 = 0,05. Los autovalores teóricos se obtienen con Q1; los empíricos con scipy.linalg.eigvals(np.cov(X_train[y_train == k].T, ddof=1)). Se ordenan de menor a mayor en ambos casos. La tabla original se completa abajo. Las pequeñas diferencias se deben a la muestra finita de 1000 puntos por clase.

Código añadido para Q10

from scipy.linalg import eigvals

for k in range(4):

cov_k = np.cov(X_train[y_train == k].T, ddof=1)

vals = np.sort(eigvals(cov_k).real)

print(k + 1, vals)

| SNR = 10 dB | Class 1 | Class 2 | Class 3 | Class 4 |
| Theoretical eigenvalues | 0.012500 / 0.037500 | 0.025000 / 0.025000 | 0.012500 / 0.037500 | 0.005000 / 0.045000 |
|  Eigenvalues from sample covariance matrices | 0.011768 / 0.036918 | 0.025492 / 0.026301 | 0.012757 / 0.039013 | 0.005088 / 0.045993 |

Q11. Include scatter plots for the linear and quadratic classifiers using SNR= +5 dB and SNR= +10 dB. Relate the shape of the clusters with the eigenvalues of the covariance matrices.

Las figuras siguientes corresponden al caso 3 y muestran las regiones predichas y las muestras. A 10 dB, los autovalores ordenados por clase son: clase 1 (0,0125; 0,0375), clase 2 (0,025; 0,025), clase 3 (0,0125; 0,0375) y clase 4 (0,005; 0,045). A 5 dB se multiplican todos por √10 ≈ 3,162278, porque la varianza es inversamente proporcional a la SNR lineal. Los semiejes aumentan por la raíz de ese factor.

ρ positivo orienta el eje mayor en (1, 1), ρ negativo en (1, −1). La clase 2 es circular; las clases 1 y 3 tienen razón de semiejes √3; la clase 4, con ρ = 0,8, tiene razón 3. Por eso la clase 4 es más alargada. Al bajar la SNR aumenta el tamaño de todas las nubes y su solapamiento. LDA dibuja fronteras rectas; QDA puede adaptarse a las orientaciones mediante fronteras curvas.

SNR 5 dB LDA

SNR 5 dB QDA

SNR 10 dB LDA

SNR 10 dB QDA

Q12. Include error probabilities, scatter plots and decision boundaries. Compare the performance of the classifier and justify the results. Include in your answer the new value of sigma[0].

Se usa SNR nominal = 10 dB y ro = [0,5; 0; −0,5; 0,8]. Se ejecuta sigma[0] *= 30 ANTES de construir M_covar. El nuevo sigma[0] es 1,5 (antes 0,05). En esta variable se guarda la varianza total, no la desviación típica. La covarianza de la clase 1 pasa a [[0,75, 0,375], [0,375, 0,75]], con autovalores 0,375 y 1,125. La matriz original de esa clase se ha multiplicado exactamente por 30.

Errores TRAIN: LDA = 0.12700 (12.700 %); QDA = 0.04875 (4.875 %). Muestra: 4000 puntos, 1000 por clase. Filas de las matrices: clase real 1 a 4; columnas: clase predicha 1 a 4.

| Clase real | LDA predicciones 1 2 3 4 | QDA predicciones 1 2 3 4 |
| 1 | 505  174  192  129 | 841  55  62  42 |
| 2 | 1  997  0  2 | 14  986  0  0 |
| 3 | 3  0  991  6 | 12  0  988  0 |
| 4 | 1  0  0  999 | 10  0  0  990 |

Distribución de las muestras

Regiones y fronteras LDA

Regiones y fronteras QDA

La clase 1 se dispersa y se solapa con las otras tres, cuyas covarianzas permanecen iguales. LDA comete 508 errores (12,70 %) y QDA 195 (4,875 %): QDA reduce el error observado en 7,825 puntos porcentuales. En clase 1, LDA solo acierta 505/1000 y QDA 841/1000. Al estimar una covarianza común, LDA mezcla la gran dispersión de esta clase con las demás. QDA representa ambas escalas y crea regiones curvas más adecuadas. La SNR de 10 dB es la nominal previa al cambio: la SNR efectiva de clase 1 se reduce a 10 − 10·log10(30) ≈ −4,77 dB. El resto conserva su SNR. Se comparan errores de entrenamiento, sin afirmar que sean errores en test.
