# ML_Lab6_report_python.docx

MACHINE LEARNING FROM DATA

Report: Lab Session 6 – Neural Networks

Names:

Group:

Instructions

Getting the material:

Download and uncompress the file Mlearn_Lab6_soft.zip

Answer the questions in the document Mlearn_Lab6_report.pdf

Questions

Q1. Which are the default parameters used by the Perceptron class? (check scikit-learn documentation). Compare the performance of the Perceptron on the two toy examples (linearly and non-linearly separable). Compare the performance of the Perceptron when using the original 2D features and features augmented by interaction

Respuesta

Parámetros por defecto: Perceptron() por defecto: penalty=None (sin regularización), alpha=0.0001, fit_intercept=True, max_iter=1000, tol=1e-3, shuffle=True, eta0=1.0 (tasa de aprendizaje), early_stopping=False, validation_fraction=0.1, n_iter_no_change=5, class_weight=None, warm_start=False, random_state=0.

| Caso | Error train | Matriz de confusión |
| Linealmente separable (2D) | 2,75 % | [[194, 6], [5, 195]] |
| No separable / XOR (2D) | 55,25 % | [[148, 252], [190, 210]] |
| No separable / XOR + x0·x1 (3D) | 6,00 % | [[376, 24], [24, 376]] |

Resultados: en el caso linealmente separable el perceptrón encuentra una recta que separa casi todo (error 2,75 %, converge en 6 épocas); los pocos fallos se deben a puntos de la clase 1 (más dispersa) que caen en la zona de la clase 0. En el problema XOR falla por completo: error 55,25 %, peor que tirar una moneda, porque ninguna recta puede separar las cuatro nubes.

Explicación breve: el perceptrón es un clasificador lineal, solo puede dibujar una frontera recta (hiperplano). Al añadir la característica de interacción x0·x1 el problema pasa a 3D, donde sí es linealmente separable (el signo de x0·x1 separa las clases). En el plano original la frontera queda como una hipérbola y el error baja al 6,00 %.

Q2. Compare the performance of the Perceptron with 3D features (with interaction) and the Multi-Layer perceptron with 2D features (you can try to improve the performance by varying some hyperparameters).

Respuesta

| Modelo (datos XOR) | Error train | Media 5 semillas | Épocas |
| Perceptrón + x0·x1 (3D) | 6,00 % | - | - |
| MLP 2D (10,) relu sgd lr=0.01 (notebook) | 4,50 % | 4,53 % | 209 |
| MLP 2D (2,) relu sgd lr=0.01 | 27,62 % | 21,65 % | 213 |
| MLP 2D (10,) tanh sgd lr=0.01 | 4,00 % | 4,18 % | 297 |
| MLP 2D (10,) relu adam lr=0.01 | 4,50 % | 4,45 % | 113 |

Resultados: el MLP con 10 neuronas ocultas usando solo las 2 características originales obtiene un error del 4,50 %, algo mejor que el perceptrón con la característica añadida a mano (6,00 %). Variando hiperparámetros: tanh baja a 4,00 %; Adam da el mismo error pero converge en menos épocas (113 frente a 209); con solo 2 neuronas el error sube a 21,65 % de media (capacidad insuficiente y muy dependiente de la inicialización).

Explicación breve: la capa oculta aprende sola las combinaciones no lineales que hacen falta (sin diseñarlas a mano), y la frontera se adapta mejor a las 4 nubes. El error no llega a 0 porque las gaussianas se solapan un poco: ese ~4 % es aproximadamente el error mínimo posible (error de Bayes).

Q3: For the MNIST task, copy the global accuracy and the confusion matrix for the training and test set and analyze the results.

Respuesta

MLP con 1 capa oculta de 10 neuronas, SGD sin momentum, resto por defecto (learning_rate_init=0.001, max_iter=200). 15 000 imágenes de train y 2 500 de test, escaladas a [0,1] con MinMaxScaler.

|  | Accuracy | Error |
| Train | 85,17 % | 14,83 % |
| Test | 81,32 % | 18,68 % |

Resultados: accuracy del 85,17 % en train y 81,32 % en test. Los dígitos más fáciles son el 0 y el 1 (recall en test 96,35 % y 97,21 %). El peor es el 5 (recall 56,56 %): 35 de sus 221 muestras de test se clasifican como 3. Otros errores frecuentes: 4→9 (24), 7→9 (20), 8→3 (19) y 2→8 (17), todos entre dígitos de forma parecida.

Explicación breve: el modelo está infraajustado (underfitting): tanto train como test son bajos y están cerca entre sí. Hay dos causas: solo 10 neuronas (poca capacidad para 784 entradas) y un SGD sin momentum con tasa pequeña (0.001), que es muy lento. Tras 200 épocas la pérdida sigue en 0.54 y no ha convergido (salta el aviso de max_iter).

Q4. For the MNIST task, analyze and compare the methods based on the loss curves.

Respuesta

Mismo MLP (10,), 200 épocas, learning_rate_init=0.01 para SGD (momentum=0.9 cuando se usa) y 0.001 para Adam.

| Solver | Loss época 10 | Loss final | Acc. train | Acc. test |
| SGD constant, no momentum | 0.867 | 0.254 | 92,82 % | 88,80 % |
| SGD constant, momentum 0.9 | 0.326 | 0.093 | 97,69 % | 89,84 % |
| SGD constant, Nesterov 0.9 | 0.324 | 0.094 | 97,67 % | 89,72 % |
| SGD invscaling, no momentum | 2.067 | 2.029 | 30,08 % | 25,76 % |
| SGD invscaling, momentum 0.9 | 0.915 | 0.815 | 77,19 % | 72,32 % |
| SGD invscaling, Nesterov 0.9 | 0.896 | 0.798 | 77,73 % | 72,84 % |
| Adam (lr=0.001) | 0.312 | 0.085 | 98,17 % | 89,36 % |

Resultados: Adam es el que más rápido baja y alcanza la pérdida más baja (0,085). SGD con momentum y con Nesterov son casi idénticos y quedan muy cerca de Adam (≈0,093). SGD sin momentum baja mucho más despacio (0,254 al final). Con 'invscaling' todas las curvas se quedan planas casi desde el principio: sin momentum el modelo prácticamente no aprende (loss ≈ 2,03, 30 % en train) y con momentum se estanca en ≈0,8.

Explicación breve: el momentum acumula la dirección de los gradientes anteriores: acelera en direcciones constantes y amortigua oscilaciones, por eso converge mucho más rápido que SGD simple. Nesterov es una corrección del momentum que aquí no aporta diferencia. Adam adapta la tasa de cada peso y además usa momentum, así que es el más rápido sin tener que ajustar nada. 'invscaling' reduce la tasa como lr/t^0.5, donde t es el número de muestras vistas (miles tras la 1ª época), así que la tasa se vuelve casi nula enseguida y el entrenamiento se congela. Nota: una pérdida de train más baja no implica mejor test; los mejores bajan a ≈0,09 pero se quedan en ≈89–90 % de test (ya hay sobreajuste).

Q5. Analyze the results provided by grid_search.cv_results_

Mention if you find significant differences in performances for some of the hyperparameters.

Respuesta

GridSearchCV con ShuffleSplit (1 partición: 75 % train / 25 % validación), 64 combinaciones, max_iter=30, solver por defecto (Adam).

| Hiperparámetro | Valores | Accuracy val. media | Diferencia |
| hidden_layer_sizes | (100,) vs (100,100) | 95,54 % vs 95,82 % | pequeña |
| activation | logistic vs relu | 95,52 % vs 95,84 % | pequeña (relu mejor) |
| alpha | 0.0001 vs 0.001 | 95,74 % vs 95,62 % | despreciable |
| batch_size | auto(200) vs 16 | 95,85 % vs 95,51 % | pequeña, pero 8x más lento |
| learning_rate | constant vs adaptive | 95,68 % vs 95,68 % | ninguna (idénticos) |
| learning_rate_init | 0.001 vs 0.01 | 95,85 % vs 95,50 % | pequeña (0.001 mejor) |

Resultados: la accuracy de validación va del 92,43 % al 96,85 % (mediana 96,08 %); la mayoría de combinaciones están entre 95 % y 97 %. Mejor combinación: relu, alpha=0.001, batch_size=16, (100,), learning_rate_init=0.001 → 96,85 % en validación.

Diferencias significativas: no hay diferencias grandes en media (< 0,5 puntos por hiperparámetro). Lo más relevante:

• learning_rate (constant/adaptive) da exactamente los mismos resultados: solo se usa con solver='sgd' y aquí el solver es Adam, así que se ignora.

• La combinación lr=0.01 + batch_size=16 es la peor (92,43 %): pasos grandes con lotes pequeños hacen el gradiente muy ruidoso.

• relu supera a logistic: todas las mejores combinaciones usan relu (logistic se satura y aprende más lento).

• batch_size=16 consigue el mejor valor pero tarda ≈282 s por ajuste frente a ≈36 s con 'auto', para una mejora de solo 0,05 puntos sobre la mejor con 'auto' (96,80 %).

• Las mejores combinaciones tienen accuracy de train = 100 %, frente a ≈97 % en validación: hay algo de sobreajuste.

Q6. Classify the training and test sets with the best hyperparameters. Compute the classification reports, accuracy, error and confusion matrices for the training and test sets. Discuss the results.

Respuesta

Mejor modelo del grid, reentrenado sobre las 15 000 imágenes de train (refit=True).

|  | Accuracy | Error |
| Train | 99,82 % | 0,18 % |
| Test | 94,88 % | 5,12 % |

| Clase (test) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| Precision | 0.959 | 0.972 | 0.922 | 0.909 | 0.963 | 0.980 | 0.955 | 0.964 | 0.949 | 0.927 |
| Recall | 0.954 | 0.983 | 0.982 | 0.980 | 0.949 | 0.896 | 0.947 | 0.926 | 0.926 | 0.930 |
| F1 | 0.957 | 0.977 | 0.951 | 0.943 | 0.956 | 0.936 | 0.951 | 0.944 | 0.937 | 0.928 |

Resultados: el test pasa del 81,32 % del modelo inicial al 94,88 % (el error baja de 18,68 % a 5,12 %). En train casi no hay errores (0,18 %; el más repetido son 15 cincos clasificados como 3). En test todas las clases tienen F1 ≥ 0,92. El 5 sigue siendo el más difícil (recall 0.896, 11 cincos → 3) y otros errores son 4→9 (8) y 7→2 (7). La precision más baja es la del 3 (0.909) y la del 2 (0.922): son las clases que "reciben" más errores.

Discusión: más neuronas (100), relu y Adam dan mucha más capacidad que el modelo de 10 neuronas, y eso elimina el infraajuste. Ahora el problema es el contrario: el train es casi perfecto y hay ≈5 puntos de diferencia con test, es decir, algo de sobreajuste. Se podría reducir con más datos (solo usamos 15 000 de 60 000), más regularización (alpha mayor), early stopping o una red convolucional, que aprovecha la estructura 2D de la imagen.
