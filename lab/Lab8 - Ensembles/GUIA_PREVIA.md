# Lab8 – Ensembles: qué estudiar antes

La teoría propia del lab (bagging, Random Forest, AdaBoost, votación, stacking, bias/varianza, OOB) está en **T5 págs. 10–33**.
Esta guía cubre **solo lo que T5 da por sabido**, ordenado por importancia. Las celdas `cN` son del notebook [Mlearn_lab8_Ensembles.ipynb](Lab8/Mlearn_lab8_Ensembles.ipynb).

Tiempo total estimado: **~2 h** (bloque 1 es el único imprescindible).

---

## 1. Árboles de decisión — IMPRESCINDIBLE (~1 h)

Es el *weak learner* de casi todo el lab: bagging (c15), Random Forest (c20), AdaBoost con *stumps* (c27) y Gradient Boosting (c30).

**Slides – [T4.4_Trees.pdf](../../teoria/slides/T4.4_Trees.pdf)**

| Págs. | Qué | Por qué lo necesitas |
|---|---|---|
| 4–13 | Qué es un árbol, cortes por features, fronteras rectas | Entender las gráficas de fronteras (c23, c28, c31) |
| 14–16 | CART: árboles binarios | Es lo que implementa `DecisionTreeClassifier` |
| 17–20 | Selección de la pregunta: impureza (entropía, Gini) | Saber qué decide cada split |
| 21–22 | Cuándo parar de dividir | Entender `max_depth`, `max_leaf_nodes` (c25, c29) |
| 28–34 | **Bias y varianza de los árboles, inestabilidad** | La motivación de todo el lab. La pág. 34 enlaza con T5 |

Saltable: 23–27 (poda), 35–38 (missing attributes, ID3/C4.5).

**Notebook – [Lab7: Mlearn_lab7_DT_RF.ipynb](../Lab7%20-%20DT_RF/Lab7/Mlearn_lab7_DT_RF.ipynb)**
- c3–c14: toy example, ver cómo crece el árbol.
- c15–c27: **regularización** (`max_depth`, `min_samples_leaf`…): sobreajuste del árbol profundo.
- c28–c32: Random Forest ya aparece aquí.
- c64+: MNIST con Random Forest (mismo dataset que la parte 2 del Lab8).

✅ **Autocheck**: ¿Qué es un *stump*? ¿Por qué un árbol sin límite de profundidad tiene bias bajo y varianza alta? ¿Qué hace `max_depth=1`?

---

## 2. Métricas: accuracy y matriz de confusión (~15 min)

Todas las celdas de evaluación usan `accuracy_score` y `confusion_matrix`.

**Slides – [T2_DecisionTheory.pdf](../../teoria/slides/T2_DecisionTheory.pdf)**

| Págs. | Qué |
|---|---|
| 73–74 | TP/FP/TN/FN, accuracy, precision, recall, F-score |
| 83 | Matriz de confusión |
| 84 | Qué métrica elegir (accuracy vale si las clases están balanceadas, como en MNIST) |

✅ **Autocheck**: en la matriz de confusión de c40, ¿qué son las filas y qué las columnas? ¿Qué significa un número alto fuera de la diagonal?

---

## 3. Probabilidades a posteriori y `predict_proba` (~15 min)

Es la base del **soft voting** (c10–c12, c42): se promedian las probabilidades de cada clase en vez de contar votos.

**Slides – [T2_DecisionTheory.pdf](../../teoria/slides/T2_DecisionTheory.pdf)**

| Págs. | Qué |
|---|---|
| 6–9 | Posterior = likelihood × prior / evidence: qué es $\Pr(\omega_i \mid \mathbf{x})$ |
| 13–15 | Regla MAP: decidir la clase con mayor posterior (= `argmax` de `predict_proba`) |

**Slides – [T4.3_NeuralNetworks.pdf](../../teoria/slides/T4.3_NeuralNetworks.pdf)**

| Págs. | Qué |
|---|---|
| 4–5 | Regresión logística: da una probabilidad, no solo una etiqueta |
| 11–12 | Softmax: probabilidades para *c* clases (lo que sale del MLP en MNIST) |

✅ **Autocheck**: ¿por qué la SVC necesita `probability=True` para entrar en un soft voting (c11) y el árbol no?

---

## 4. Train / validación / test (~20 min)

En la parte 2 (c35, c42–c45) el ensemble se **elige en validación** y se **evalúa una sola vez en test**. Si no tienes clara esta separación, el resultado del lab no tiene sentido.

**Notebook – [Lab4: Mlearn_lab4_crossvalidation.ipynb](../Lab4%20-%20Cross-Validation/Lab4/Mlearn_lab4_crossvalidation.ipynb)**
- c1: por qué hace falta validar.
- c12–c16: entrenar con todo vs. separar train/validación.
- c38–c43: **validación para seleccionar modelos** (es exactamente lo que hace c42 del Lab8 con las combinaciones).

✅ **Autocheck**: si en c42 eligieras la mejor combinación mirando el test, ¿qué le pasaría al accuracy que reportas?

---

## 5. Los otros modelos como "cajas negras" (~20 min, opcional)

En la parte 2 de MNIST, SVM, MLP, KNN, regresión logística y PCA solo actúan como **votantes distintos**. Basta con saber *qué tipo de frontera hace cada uno* (por eso cometen errores distintos y el ensemble funciona → heatmap de correlación de errores, c46).

| Modelo (lab8) | Idea mínima | Dónde mirarlo |
|---|---|---|
| Regresión logística (`lr`) | Frontera **lineal** | [T4.3](../../teoria/slides/T4.3_NeuralNetworks.pdf) págs. 7–9, 13–14 |
| SVM RBF (`svm`) | Frontera no lineal mediante kernel; `C` controla el margen | [T4.2](../../teoria/slides/T4.2_SVM.pdf) págs. 26–27 (margen blando), 30–34 (kernels) |
| KNN (`knn`) | Vota entre los *k* vecinos más cercanos; necesita escalar features | [T4.1](../../teoria/slides/T4.1_KNN.pdf) págs. 26–28, 30 · notebook Lab3 |
| MLP (`mlp`) | Red neuronal; `early_stopping` usa una parte del train como validación | [T4.3](../../teoria/slides/T4.3_NeuralNetworks.pdf) págs. 23–26 · notebook [Lab6](../Lab6%20-%20NN/Lab6/Mlearn_lab6_MLP.ipynb) (también carga MNIST) |
| PCA (en `svm` y `knn`) | Reduce 784 píxeles a 50 componentes → mucho más rápido | [T3](../../teoria/slides/T3_FeatureSelection.pdf) págs. 13–16 |

Curiosidad: [T3](../../teoria/slides/T3_FeatureSelection.pdf) pág. 12 ya menciona Random Forest como alternativa a reducir features, y [T4.1](../../teoria/slides/T4.1_KNN.pdf) pág. 28 explica el voto por mayoría y el voto ponderado (la misma idea que el `VotingClassifier`).

---

## Lo que NO necesitas para este lab

- T1 (introducción general), T0 (matemáticas).
- T2: riesgo mínimo, Neyman-Pearson, Gaussianas, ML estimation, ROC.
- T4.2: derivación del SVM (dual, Lagrange). T4.3: backpropagation y optimizadores. T3: MDA y demostraciones de PCA.
- T4.4: poda (23–27).

## Orden recomendado

1. Bloque 1 (árboles) → 2. T5 págs. 10–33 → 3. bloques 2–4 → 4. notebook Lab8 parte 1 (moons) → 5. bloque 5 si lo necesitas → 6. notebook Lab8 parte 2 (MNIST).
