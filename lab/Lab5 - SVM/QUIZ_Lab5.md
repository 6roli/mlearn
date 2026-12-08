# Quiz-Lab5: SVM

Preguntas del quiz de Moodle (jueves 12/11/2026) con las respuestas que se dieron entonces.

**Respuestas:** 1. b,d  2. c  3. a,c,d  4. a,c,d  5. c  6. a,b  7. c  8. a,c,d  9. b

---

### 1. You have trained a linear SVM classifier but it seems to underfit. What can you do to avoid underfitting? Select the correct answers.
- a. changing C does not avoid underfitting
- b. increase the parameter C
- c. decrease the parameter C
- d. increasing C can lead to overfitting

**Respuesta: b, d.** Un C bajo da un margen ancho y tolera muchos errores (underfitting); subir C ajusta más el modelo, y si se sube demasiado aparece overfitting. La c empeora el underfitting.

### 2. In an SVM with a Gaussian kernel (RBF), what is the effect of setting an extremely high value of hyperparameter 'gamma'?
- a. The decision boundary will approximate a perfect straight line regardless of the dataset
- b. The decision boundary becomes smooth, linear, and highly generalizable
- c. The radius of influence of each support vector is reduced, forcing the model to create complex, tight decision boundaries around the data points
- d. The model completely ignores the regularization dictated by the 'C' parameter

**Respuesta: c.** K(x,x') = exp(−γ‖x−x'‖²): con γ alto cada vector de soporte influye solo muy cerca, así que la frontera es muy compleja (overfitting). La a y la b describen un γ bajo; C sigue actuando (d falsa).

### 3. If we train a linear SVM on a dataset with overlapping classes and drastically reduce the value of the hyperparameter C:
- a. The model generalizes better reducing the risk of overfitting
- b. The model becomes more sensitive to individual outliers
- c. The margin of separation becomes wider (soft margin)
- d. More misclassifications or points inside the margin are allowed during training

**Respuesta: a, c, d.** C bajo implica más regularización, margen más ancho y más violaciones toleradas. La b es al revés: es un C alto el que hace al modelo sensible a outliers. (Si C baja *demasiado* puede haber underfitting, pero la a se suele dar por buena.)

### 4. During the training of a non-linear SVM (RBF kernel), if we select highly non-optimal hyperparameters and observe that the classifier yields a performance equivalent to predicting almost exclusively the majority class:
- a. The classifier has degenerated into a trivial or majority class estimator due to a poor optimization of parameters
- b. This behavior suggests that the class imbalance in the training set is mathematically impossible to resolve using an RBF kernel, meaning hyperparameter tuning will have no effect on the predictions
- c. It is necessary to perform a hyperparameter search to find a balanced combination of 'C' and 'gamma' that allows proper convergence
- d. The model is suffering from underfitting because the choice of hyperparameters restricts its capacity to learn the non-linear boundaries of the minority class

**Respuesta: a, c, d.** Es un clasificador trivial por malos hiperparámetros (underfitting); se arregla buscando C y gamma (GridSearchCV). La b es falsa: el ajuste sí cambia las predicciones.

### 5. Why is it best practice to use a Pipeline object with StandardScaler and SVC when training an SVM?
- a. Solely because it reduces the execution time by 90%
- b. Because an SVM cannot process features unless they are strictly scaled between 0 and 1
- c. Because it prevents features with very large numerical ranges from dominating and disproportionately influencing the distance function over features with smaller ranges
- d. Because the Pipeline automatically reduces the dimensions of the dataset by applying PCA

**Respuesta: c.** La SVM depende de distancias; sin escalar dominan las variables con rango grande. Además, dentro del Pipeline el scaler se ajusta solo con el train de cada fold (evita data leakage).

### 6. You have trained a SVM classifier with a Gaussian kernel, but it seems to overfit the training set. How can you modify hyperparameters 'gamma' and 'C' to solve this issue?
- a. decrease 'C'
- b. decrease 'gamma'
- c. increase 'C'
- d. increase 'gamma'

**Respuesta: a, b.** Bajar C regulariza más y bajar gamma da una frontera más suave.

### 7. A SVM trained to solve a binary classification provided the following results: among 200 items that actually belong to the positive class (y = 1), 82% were classified correctly, and among 100 items in the negative class (y = 0) only 75% were classified correctly. What is the precision of this model?
- a. 0.75
- b. 0.82
- c. 0.87
- d. 0.68

**Respuesta: c.** TP = 164, FN = 36, TN = 75, FP = 25. Precision = 164 / (164 + 25) ≈ 0.87. (0.82 es el recall y 0.75 la especificidad.)

### 8. Spam classifier (y = 1 spam), training set with 99% non-spam and 1% spam. Which of the following statements are true? Select all that apply.
- a. If you always predict non-spam (output y=0), your classifier will have 99% accuracy on the training set, and it will likely perform similarly on the validation set.
- b. If you always predict non-spam (output y=0), your classifier will have 99% accuracy on the training set, but it will do much worse on the validation set because it has overfit the training data.
- c. A good classifier should have both a high precision and high recall on the validation set.
- d. If you always predict non-spam (output y=0), your classifier will have an accuracy of 99%.

**Respuesta: a, c, d.** Predecir siempre la clase mayoritaria da un 99 % de accuracy en train y en validación (misma distribución), pero un recall de 0. Un clasificador constante no puede sobreajustar (b falsa).

### 9. Hyperparameter optimization for a Gaussian SVM on the SPAM dataset with C = [0.1, 1, 10, 100, 500], h = [0.0001, 0.001, 0.01, 0.1, 1]. Select all that apply.
- a. the optimal value of C is 1
- b. the optimal value of h is 0.001
- c. the optimal value of C is 10
- d. the optimal value of C is 0.1
- e. the optimal value of h is 0.1

**Respuesta: b.** Se ejecutó la búsqueda con esta rejilla (Pipeline StandardScaler + SVC rbf, split 80/20 estratificado): gamma óptimo = 0.001 en todas las configuraciones probadas; el C óptimo salió 100 o 500, nunca 0.1, 1 ni 10.
