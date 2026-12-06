# ML_Lab7_report_python.docx

MACHINE LEARNING FROM DATA

Report: Lab Session 7 – Decision Trees and Random Forests

Names:

Group:

Instructions

Download and uncompress the file Mlearn_Lab7.zip

Answer the questions in the document Mlearn_Lab7_report_docx

Questions

Default parameters:

Q1: For the tree trained with the default parameters, copy the training, and test classification errors and the confusion matrices.

Respuesta

DecisionTreeClassifier(random_state=1) con los parámetros por defecto (criterion='gini', max_depth=None, min_samples_split=2, min_samples_leaf=1, ccp_alpha=0). Split 80/20: 280 muestras de train y 71 de test. Clases: b (bad) y g (good). El árbol resultante tiene 18 hojas y profundidad 9.

|  | Error | Accuracy | Matriz de confusión [b, g] |
| Train | 0,00 % | 100 % | [[98, 0], [0, 182]] |
| Test | 19,72 % | 80,28 % | [[22, 6], [8, 35]] |

Resultados: en train no comete ningún error (todas las hojas son puras), pero en test falla 14 de 71 muestras: 6 'b' clasificadas como 'g' y 8 'g' clasificadas como 'b'. Recall test: b 0.79, g 0.81.

Explicación breve: un árbol sin restricciones crece hasta que todas las hojas son puras, así que memoriza el conjunto de entrenamiento (incluido el ruido). La diferencia entre 0 % de error en train y casi 20 % en test es un caso claro de sobreajuste (overfitting): el árbol tiene varianza alta.

Feature importances:

Q2: Visualize the tree and analyze the questions at each node. Compute the feature-importances. Which are the most relevant features for the classification task?

Respuesta

Primeras preguntas del árbol (índices de columna 0–33):

| Nodo | Pregunta | Muestras [b, g] | Gini |
| Raíz | feature_26 <= 1.0  (es decir, ¿feature_26 < 1?) | 280 [98, 182] | 0.455 |
| Izq. (sí) | feature_4 <= 0.041 | 209 [35, 174] | 0.279 |
| Izq.-izq. | hoja → b | 21 [21, 0] | 0 |
| Izq.-der. | feature_6 <= 0.019 | 188 [14, 174] | 0.138 |
| Der. (no: feature_26 = 1) | feature_5 <= 0.02 … | 71 [63, 8] | 0.200 |

| Feature | 26 | 4 | 3 | 6 | 33 | 30 | 16 | 5 | 20 | 29 | 15 | 21 |
| Importancia | 0.431 | 0.254 | 0.071 | 0.047 | 0.045 | 0.031 | 0.028 | 0.025 | 0.022 | 0.019 | 0.015 | 0.012 |

Resultados: solo 12 de las 34 variables aparecen en el árbol; las otras 22 tienen importancia 0 (la columna 1 es constante, siempre 0). Las más relevantes son feature_26 (43 %) y feature_4 (25 %): entre las dos suman casi el 70 % de la reducción de impureza. La raíz separa las muestras con feature_26 = 1 (valor máximo, 71 muestras, 89 % 'b') del resto; en la rama izquierda, feature_4 <= 0.04 da una hoja pura de 21 'b'. Con solo esas dos preguntas ya queda una rama de 188 muestras con 93 % 'g'.

Explicación breve: la importancia de una variable es la reducción total (normalizada) de impureza Gini que producen los splits que la usan, ponderada por el número de muestras del nodo. Las preguntas cercanas a la raíz afectan a más muestras y por eso pesan más. Los niveles profundos usan muchas variables distintas para separar pocas muestras: eso es ajuste a casos concretos (sobreajuste), no conocimiento general.

Regularization:

Q3: Copy and analyze the results (errors, confusion matrices and plots) and compare with the results obtained with the default parameters.

Respuesta

GridSearchCV con StratifiedKFold de 5 folds sobre max_leaf_nodes = 2, 12, …, 92 y min_samples_split = 2, 3, 4 (30 combinaciones). Mejor: max_leaf_nodes=22, min_samples_split=4, accuracy CV = 90,0 %.

| Modelo | Error train | Error test | Matriz test | Hojas / profundidad |
| Por defecto | 0,00 % | 19,72 % | [[22, 6], [8, 35]] | 18 / 9 |
| Grid (22, 4) | 0,00 % | 19,72 % | [[22, 6], [8, 35]] | 18 / 9 |

Resultados: el error de validación baja de 18,2 % (2 hojas) a 10,7 % (22 hojas, o 10,0 % con min_samples_split=4) y a partir de ahí es plano: con 22 hojas o más el árbol ya no crece más porque llega a hojas puras con unas 18 hojas. Por eso el modelo elegido es prácticamente el mismo árbol que el de por defecto (18 hojas, profundidad 9): mismo error de train (0 %) y mismo error de test (19,72 %), con la misma matriz de confusión. Solo cambian 2–3 splits profundos sin efecto en test. Las diferencias en el grid son muy pequeñas (89,3 % vs 90,0 %) frente a la desviación entre folds (~1,5 %).

Explicación breve: max_leaf_nodes solo regulariza si es menor que el número de hojas que el árbol tendría sin límite (18). La rejilla salta de 12 a 22, así que no prueba valores entre 12 y 18, y min_samples_split=2–4 es una restricción muy débil. Por eso esta estrategia no reduce el sobreajuste. Además, el error de test (19,7 %) es bastante mayor que el de validación (10 %): con solo 71 muestras de test la estimación es muy ruidosa (cada error vale 1,4 %).

Tree pruning:

Q4: Copy and analyze the results (errors, confusion matrices and plots) and compare with the results obtained with the previous strategy (regularization).

Respuesta

GridSearchCV (5 folds estratificados) sobre ccp_alpha = [0, 0.01, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3]. Mejor: ccp_alpha = 0.05 (empata con 0.1), accuracy CV = 89,3 %.

| ccp_alpha | 0 | 0.01 | 0.05 | 0.1 | 0.15 | 0.2 | 0.25 | 0.3 |
| Error train (CV) | 0,0 % | 2,2 % | 8,0 % | 8,0 % | 15,5 % | 26,8 % | 35,0 % | 35,0 % |
| Error validación | 11,4 % | 13,2 % | 10,7 % | 10,7 % | 18,2 % | 28,6 % | 35,0 % | 35,0 % |

| Modelo | Error train | Error test | Matriz train | Matriz test | Hojas |
| Por defecto / grid | 0,00 % | 19,72 % | [[98, 0], [0, 182]] | [[22, 6], [8, 35]] | 18 |
| Podado α=0.05 | 7,86 % | 14,08 % | [[84, 14], [8, 174]] | [[23, 5], [5, 38]] | 3 |

Resultados: el árbol podado solo tiene 3 hojas y profundidad 2: si feature_26 = 1 → b; si no, feature_4 <= 0.04 → b, y si no → g. Aunque ahora comete errores en train (7,86 %), el error de test baja de 19,72 % a 14,08 % (10 errores en lugar de 14; recall b 0.82, g 0.88) y la diferencia entre train y test se reduce de ~20 a ~6 puntos. En la curva se ve el compromiso sesgo-varianza: con α=0 el error de train es 0 pero la validación es peor; con α=0.05–0.1 la validación es mínima; con α ≥ 0.15 se poda demasiado (underfitting) y con α ≥ 0.25 queda solo la raíz, que predice siempre 'g' (error = 35 %, la proporción de 'b').

Explicación breve: la poda de coste-complejidad minimiza R_α(T) = R(T) + α·|hojas|: cada hoja extra tiene un coste α, así que solo se mantienen los splits que reducen la impureza total más de lo que cuestan. Es una regularización mucho más efectiva que la estrategia anterior porque elimina las ramas profundas que sobreajustaban, y además da un modelo muy simple e interpretable. Nota: el camino de poda tiene α efectivos en 0.0213, 0.1156 y 0.1962, por eso α=0.05 y α=0.1 dan exactamente el mismo árbol.

Random Forests:

Q5: Copy and analyze the results (errors, confusion matrices and plots) and compare with the results obtained with decision trees.

Respuesta

RandomForestClassifier(criterion='entropy', min_samples_leaf=5, random_state=1), con el resto por defecto (100 árboles, max_features='sqrt' ≈ 5 variables por split, bootstrap=True).

| Modelo | Error train | Error test | Matriz test [b, g] | Recall b / g (test) |
| Árbol por defecto | 0,00 % | 19,72 % | [[22, 6], [8, 35]] | 0.79 / 0.81 |
| Árbol grid (leaf nodes/split) | 0,00 % | 19,72 % | [[22, 6], [8, 35]] | 0.79 / 0.81 |
| Árbol podado (α=0.05) | 7,86 % | 14,08 % | [[23, 5], [5, 38]] | 0.82 / 0.88 |
| Random Forest | 2,86 % | 9,86 % | [[22, 6], [1, 42]] | 0.79 / 0.98 |

Matriz de confusión train RF: [[91, 7], [1, 181]]. Importancias RF (top): feature_4 0.154, feature_26 0.143, feature_6 0.083, feature_2 0.077, feature_17 0.035, …; 33 de las 34 variables tienen importancia > 0.

Resultados: el Random Forest es el mejor modelo: error de test 9,86 % (accuracy 90,1 %), la mitad que el árbol por defecto y 4 puntos mejor que el podado. Casi todas las 'g' se clasifican bien (42/43); los errores restantes son 6 'b' predichas como 'g' (la clase minoritaria). Las variables más importantes siguen siendo 4 y 26, pero la importancia está mucho más repartida que en un árbol único.

Explicación breve: cada árbol se entrena con una muestra bootstrap y en cada split solo puede elegir entre un subconjunto aleatorio de variables. Así los árboles son distintos y sus errores están poco correlacionados; al promediar sus probabilidades, la varianza baja mucho sin aumentar apenas el sesgo. min_samples_leaf=5 impide hojas con 1 muestra, por eso el error de train ya no es 0 (2,86 %). El precio es la interpretabilidad: ya no hay un único árbol de 3 hojas que se pueda leer.

Random Forests on MNIST:

Q6: Copy and analyze the results (errors, confusion matrices and plots) and compare with the results obtained in Lab6 using Neural Networks.

Respuesta

15 000 imágenes de train y 2 500 de test (las mismas que en el Lab6; cargadas con fetch_openml porque TensorFlow no está instalado, mismo orden que mnist.load_data()). GridSearchCV con 3 folds sobre n_estimators = [50, 100] y max_features = ['sqrt', 'log2'].

| n_estimators | max_features | Acc. train (CV) | Acc. validación | Tiempo/fit |
| 50 | sqrt | 100 % | 94,33 % | 0,8 s |
| 100 | sqrt | 100 % | 94,82 % | 1,6 s |
| 50 | log2 | 100 % | 93,87 % | 0,5 s |
| 100 | log2 | 100 % | 94,51 % | 0,8 s |

Mejor: n_estimators=100, max_features='sqrt' (28 píxeles por split).

| Modelo | Acc. train | Acc. test | Error test |
| Random Forest (100, sqrt) | 100 % | 93,40 % | 6,60 % |
| Lab6: MLP (10,) SGD sin momentum | 85,17 % | 81,32 % | 18,68 % |
| Lab6: MLP mejor del grid (100,) relu Adam | 99,82 % | 94,88 % | 5,12 % |

| Clase (test) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| Precision | 0.927 | 0.972 | 0.931 | 0.902 | 0.955 | 0.957 | 0.930 | 0.940 | 0.943 | 0.882 |
| Recall | 0.991 | 0.976 | 0.924 | 0.945 | 0.920 | 0.910 | 0.951 | 0.911 | 0.893 | 0.922 |
| F1 | 0.958 | 0.974 | 0.927 | 0.923 | 0.937 | 0.933 | 0.941 | 0.925 | 0.917 | 0.902 |

Resultados: accuracy 100 % en train (matriz diagonal) y 93,40 % en test. Las clases más fáciles son 0 y 1 (recall 0.99 y 0.98); las más difíciles 8 (recall 0.89) y 9 (precision 0.88). Errores más frecuentes: 4→9 (15), 7→2 (9), 8→9, 5→3, 9→3, 2→7 y 2→6 (5–6 cada uno), todos entre dígitos de forma parecida. En el mapa de importancias los píxeles del borde tienen importancia 0 (siempre son negros) y los más importantes están en la zona central, donde se diferencia el trazo de los dígitos.

Explicación breve: el RF supera con mucho al MLP pequeño del Lab6 (81,32 %), que estaba infraajustado, y queda solo 1,5 puntos por debajo del mejor MLP (94,88 %). Ventajas del RF: casi no necesita ajustar hiperparámetros ni escalar los datos, entrena en ~2 s (frente a minutos para el grid del MLP) y da importancias de píxeles interpretables. Inconvenientes: 100 % en train frente a 93 % en test indica que los árboles memorizan el train (aunque el promedio controla la varianza), y trata cada píxel como una variable independiente sin aprovechar la estructura 2D, igual que el MLP. Una red convolucional (o más datos de entrenamiento) daría mejores resultados que ambos.
