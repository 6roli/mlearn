# Mlearn_Lab2_PCA_MDA_report.docx

MACHINE LEARNING FROM DATA

Report: Lab Session 2 – Feature selection – PCA and MDA

Names:

Instructions

Download and uncompress the file Mlearn_Lab2.zip

Answer the questions in the document Mlearn_Lab2_report_surnames.doc

Questions

Criterio de revisión: respuestas previas correctas conservadas; errores y resultados mal ubicados en rojo; correcciones y respuestas completadas en verde. Las respuestas ya añadidas a Q1–Q4 permanecen en azul. LC = LDA; QC = QDA.

Q1: Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR=10dB. In this case PCA is used for feature selection. Discuss the results. Analyze the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC | 0,000 % | 0,000 % | 0,000 % | 0,000 % | 2,600 % | 1,933 % |
| QC | 0,000 % | 0,000 % | 0,000 % | 0,000 % | 2,267 % | 1,200 % |

Respuesta añadida

Errores expresados en porcentaje. LC = LDA; QC = QDA.

Resultados: con 3 y 2 características, LC (LDA) y QC (QDA) no cometen errores en train ni en test. Al pasar a 1D, el error de test sube al 2,600 % con LC y al 2,267 % con QC.

Scatter: en PCA 2D las tres nubes están bien separadas. En 1D, la clase 0 sigue separada, pero las clases 1 y 2 se solapan y concentran los errores.

Explicación breve: dos componentes conservan el 96,208 % de la varianza y mantienen la separación. Una conserva el 83,461 %, pero pierde información discriminante. QC aprovecha las distintas dispersiones y obtiene algo menos de error en 1D.

Q2: Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR=10dB. In this case MDA is used for feature selection. Discuss the results. Analyse the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC | 0,000 % | 0,000 % | 0,000 % | 0,000 % | 7,867 % | 7,667 % |
| QC | 0,000 % | 0,000 % | 0,000 % | 0,000 % | 7,733 % | 7,533 % |

Respuesta añadida

Errores expresados en porcentaje. LC = LDA; QC = QDA.

Resultados: con 3 características y con MDA 2D, ambos clasificadores tienen error cero. Con MDA 1D, el error de test es 7,867 % para LC y 7,733 % para QC.

Scatter: las clases se separan en el plano MDA 2D. En 1D, la clase 0 queda apartada, mientras que las clases 1 y 2 se solapan.

Explicación breve: MDA utiliza las etiquetas y permite como máximo dos componentes con tres clases. En esta ejecución, conservar solo la primera dirección discriminante pierde la separación entre las clases 1 y 2; por eso MDA 1D resulta peor que PCA 1D. MDA no garantiza menor error para cualquier dimensión.

Q3: Use PCA for feature selection. Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR= 0 dB. Discuss the results. Analyse the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC | 13,200 % | 12,267 % | 19,867 % | 20,133 % | 22,400 % | 21,333 % |
| QC | 6,267 % | 6,733 % | 17,267 % | 18,667 % | 21,000 % | 21,933 % |

Respuesta añadida

Errores expresados en porcentaje. LC = LDA; QC = QDA.

Resultados: al bajar la SNR a 0 dB aumenta el ruido. En 3D, el error de test es 13,200 % con LC y 6,267 % con QC. Tras PCA 2D sube al 19,867 % y 17,267 %; en 1D alcanza el 22,400 % y 21,000 %, respectivamente.

Scatter: en 2D las nubes presentan mayor dispersión y solapamiento que a 10 dB. En 1D los intervalos de las tres clases se superponen, especialmente los de las clases 1 y 2.

Explicación breve: PCA conserva varianza total, que también incluye ruido. Dos componentes retienen el 84,416 % y una el 64,231 %, pero se pierde información útil para clasificar. QC mejora el error de test frente a LC porque puede modelar una covarianza diferente por clase.

Q4: Use MDA for feature selection. Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR= 0 dB. Discuss the results. Analyse the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC | 13,200 % | 12,267 % | 13,200 % | 12,267 % | 28,800 % | 27,533 % |
| QC | 6,267 % | 6,733 % | 8,067 % | 8,133 % | 28,067 % | 27,667 % |

Respuesta añadida

Errores expresados en porcentaje. LC = LDA; QC = QDA.

Resultados: MDA 2D mantiene el error de LC respecto a 3D (13,200 % en test). En QC, el error pasa del 6,267 % en 3D al 8,067 % en 2D, todavía inferior al 17,267 % de PCA 2D. MDA 1D empeora: 28,800 % con LC y 28,067 % con QC en test.

Scatter: en MDA 2D las clases 1 y 2 se distinguen mejor que en PCA 2D, aunque queda solapamiento cerca del centro. En 1D se superponen fuertemente; la clase 0 también invade parte de sus intervalos.

Explicación breve: las dos direcciones MDA conservan la información necesaria para la regla lineal, pero pueden perder información de covarianzas útil para QC. Una dirección es insuficiente. En estos resultados, dos componentes MDA ofrecen el mejor equilibrio al reducir dimensión; train y test son próximos y no sugieren sobreajuste fuerte.

Q5. Include the plots of the phoneme spectra.

Cada curva fina es una muestra de un fonema; la curva negra indica su media. El panel inferior derecho compara las medias de las cinco clases. Las 256 features son valores de log-potencia en frecuencias entre 0 y aproximadamente 8 kHz. Se mantiene la etiqueta «dc» usada en el notebook.

Una separación entre medias sugiere frecuencias útiles, pero la dispersión y el solapamiento de las muestras también determinan la capacidad de clasificación.

Q6. Include the error probabilities for the training and test sets obtained with the linear classifier (LC) and the quadratic classifier (QC), using all the features. Discuss the results.

Tu respuesta: LDA test and train error are almost the same with low error with good results

Tu respuesta: for QDA it looks like it has overfitted a little , why?

Corrección: el comentario sobre LDA es razonable, pero las cifras que habías pegado corresponden a las primeras 64 features. Q6 pide las 256. En QDA, con todas las features el sobreajuste es fuerte: el error de training es casi cero y el de test es aproximadamente 17 %.

Resultados que habías incluido, correspondientes a 64 features:

| Clasificador | Error train | Error test |
| LC | 7,668 % | 7,982 % |
| QC | 5,260 % | 11,234 % |

Resultados correctos para Q6: las 256 features.

| Clasificador | Error train | Error test |
| LC | 6,147 % | 7,317 % |
| QC | 0,032 % | 16,999 % |

LDA estima una covarianza compartida; QDA estima una por clase. Con 256 variables hay 32 896 parámetros de covarianza por clase para QDA, lo que aumenta la variabilidad de la estimación. LDA generaliza mejor en esta partición. El principal problema de QDA no es su error de training, sino la gran diferencia con el de test.

Q7. Include the confusion matrices for the test set obtained with the linear classifier (LC) and the quadratic classifier (QC), using all the features. Discuss the results.

Tu respuesta: The confusion matrices show the quantity of aciertos en la diagonal y cuanto fallaron fuera de ella es otra representación del error o del accuracy separado según features 5

Corrección: las filas representan las cinco clases reales y las columnas las clases predichas; no representan features. La diagonal cuenta aciertos y el resto, confusiones. Orden: aa, ao, dc, iy, sh. Las filas suman 208, 307, 227, 349 y 262 muestras; total de test: 1353.

Matrices que habías pegado en Q6 (64 features):

LC con 64 features

| Real / predicha | aa | ao | dc | iy | sh |
| aa | 157 | 51 | 0 | 0 | 0 |
| ao | 48 | 259 | 0 | 0 | 0 |
| dc | 0 | 0 | 221 | 4 | 2 |
| iy | 0 | 0 | 1 | 348 | 0 |
| sh | 1 | 0 | 0 | 1 | 260 |

QC con 64 features

| Real / predicha | aa | ao | dc | iy | sh |
| aa | 142 | 65 | 0 | 0 | 1 |
| ao | 67 | 237 | 1 | 0 | 2 |
| dc | 0 | 0 | 222 | 4 | 1 |
| iy | 0 | 0 | 9 | 338 | 2 |
| sh | 0 | 0 | 0 | 0 | 262 |

Matrices correctas para Q7 (256 features):

LC (LDA)

| Real / predicha | aa | ao | dc | iy | sh |
| aa | 164 | 44 | 0 | 0 | 0 |
| ao | 48 | 259 | 0 | 0 | 0 |
| dc | 0 | 0 | 221 | 6 | 0 |
| iy | 0 | 0 | 1 | 348 | 0 |
| sh | 0 | 0 | 0 | 0 | 262 |

QC (QDA)

| Real / predicha | aa | ao | dc | iy | sh |
| aa | 43 | 163 | 0 | 1 | 1 |
| ao | 4 | 301 | 0 | 1 | 1 |
| dc | 0 | 1 | 170 | 55 | 1 |
| iy | 0 | 0 | 1 | 348 | 0 |
| sh | 0 | 0 | 1 | 0 | 261 |

Con LC, aa y ao concentran 92 de los 99 errores. Con QC, 163 muestras aa se predicen como ao y 55 muestras dc como iy. Hay 230 errores en total. QC mejora el ajuste de training, pero empeora claramente la generalización; las covarianzas estimadas con tantas variables son menos estables.

Q8. Which features would you choose? Show the error probabilities for the training and test sets obtained with the linear and the quadratic classifier. Compare with the previous case (using all features) and discuss the results.

Tu respuesta: Using only two feautres the error for both train and tests increase significantly, compared to the previouse case.

Tu respuesta: LDA and QDA is not able to separate as efficiently the classes with onlly two features.

Tu respuesta: Looking at the matrix it looks like class1 is often confused with class 2, i would choose the features that minimize the error, howver best i can do is 10 and 25, that is where classes seem most separated in the scatter plot

Corrección: mantenemos los índices [10, 25] (contando desde cero), aproximadamente 0,3125 y 0,78125 kHz según el eje del notebook. Son una elección manual exploratoria, no una pareja demostrada como óptima. La separación de las medias no basta: hay que considerar también la dispersión de cada clase. Para elegir una pareja por su error se debe usar validación dentro de training, sin optimizar sobre test.

| Clasificador | Error train | Error test |
| LC | 28,454 % | 28,086 % |
| QC | 27,376 % | 27,642 % |

Con dos features, los errores de test son 28,086 % (LC) y 27,642 % (QC), mayores que con 256 features: 7,317 % y 16,999 %. También empeoran frente a 64 features: 7,982 % y 11,234 %. La proximidad entre training y test indica que aquí domina la falta de información discriminante, sin una brecha grande de sobreajuste.

Q9. Include the scatter plot and decision boundaries obtained. Discuss the results.

Se muestran las muestras de test y las regiones predichas por modelos ajustados solo con training. LC genera fronteras lineales entre clases; QC permite fronteras cuadráticas. Con las features 10 y 25 las clases se solapan, especialmente aa y ao, por lo que una frontera más flexible solo mejora ligeramente el error.

En la celda del notebook que dibuja rectas a partir de cada coeficiente de LDA, las rectas corresponden a puntuaciones de clase iguales a cero. La frontera real entre dos clases se obtiene igualando sus puntuaciones. Las regiones calculadas con predict, como en esta figura, muestran directamente la clasificación efectiva.

Q10. Show the error curves for the linear and the quadratic classifier on the training and on the test set.

PCA se ajusta exclusivamente con las 3156 muestras de training; las 1353 de test se proyectan con la misma transformación. Se evalúan las 256 dimensiones posibles con la partición estratificada y random_state=5. Las líneas continuas muestran training y las discontinuas, test.

PCA ordena componentes por varianza, no por capacidad de distinguir fonemas. Con muy pocas componentes se pierde información útil; con muchas, especialmente para QC, puede aumentar la diferencia entre training y test.

Q11. Discuss which dimension is the most adequate for the linear classifier and which is the best one for the quadratic classifier. Remember that it is important not to overfit on the training data (the test error should not be much larger than the training error).

| Modelo | d con mínimo test observado | Train | Test |
| LC | 85 | 7,288 % | 6,652 % |
| QC | 7 | 7,636 % | 7,982 % |

Estos son los mínimos observados en esta partición, no una selección independiente del modelo. Para fijar la dimensión se debe utilizar validación cruzada dentro de training y evaluar una única vez en un test reservado. QC necesita controlar más la dimensión porque estima una covarianza por clase; la caída del error de training por sí sola no justifica conservar más componentes.

Para LC conviene retener suficientes componentes para conservar la información discriminante. Para QC conviene una dimensión que combine error de validación bajo y una diferencia moderada entre training y validación; conservar las 256 features produce una brecha de sobreajuste muy grande.

Q12. Which is the maximum number of features dmax? Show the error curves for the linear and the quadratic classifier on the training and on the test set.

Con cinco clases y 256 variables, MDA admite dmax = min(256, 5 − 1) = 4 componentes discriminantes. La reducción MDA se ajusta con training y las etiquetas de training; después se entrenan LC y QC en el espacio proyectado.

| d | LC train | LC test | QC train | QC test |
| 1 | 46,610 % | 47,302 % | 46,229 % | 46,415 % |
| 2 | 27,503 % | 28,307 % | 26,616 % | 26,903 % |
| 3 | 12,769 % | 14,043 % | 12,769 % | 13,452 % |
| 4 | 6,147 % | 7,317 % | 5,925 % | 7,391 % |

Q13. Compare results and discuss the use of PCA and MDA for the Phoneme dataset using between 1 and dmax features

| Método | d | LC train | LC test | QC train | QC test |
| PCA | 1 | 40,209 % | 41,168 % | 40,494 % | 40,946 % |
| MDA | 1 | 46,610 % | 47,302 % | 46,229 % | 46,415 % |
| PCA | 2 | 18,473 % | 17,738 % | 18,441 % | 17,738 % |
| MDA | 2 | 27,503 % | 28,307 % | 26,616 % | 26,903 % |
| PCA | 3 | 12,167 % | 12,195 % | 12,262 % | 12,417 % |
| MDA | 3 | 12,769 % | 14,043 % | 12,769 % | 13,452 % |
| PCA | 4 | 10,932 % | 10,791 % | 10,013 % | 10,126 % |
| MDA | 4 | 6,147 % | 7,317 % | 5,925 % | 7,391 % |

PCA busca direcciones de varianza total máxima sin usar las etiquetas. MDA utiliza las clases y busca direcciones con separación entre medias grande respecto a la dispersión interna. Por eso pueden dar errores muy diferentes con el mismo número de componentes; la comparación anterior usa las mismas muestras y la misma partición.

Con las cuatro componentes MDA, LC conserva el espacio discriminante necesario para su regla de decisión y reproduce el resultado de LC con las 256 variables, salvo diferencias numéricas. Para QC esa equivalencia no está garantizada: la separación también depende de diferencias entre covarianzas, que MDA puede descartar.

Las dimensiones pequeñas reducen el número de parámetros de QC y pueden mejorar su generalización. Una sola componente puede ser insuficiente para separar cinco fonemas. La elección entre PCA y MDA y de su dimensión debe basarse en validación dentro de training, no en buscar repetidamente el menor error del test.
