# Quiz-Lab8: Ensembles

Preguntas del quiz de Moodle (jueves 10/12/2026) con las respuestas que se dieron entonces.

**Respuestas:** 1. a,b,d  2. a,c,d  3. b,c  4. a  5. a,b  6. a,b,d  7. b,d  8. b,c  9. b,c  10. a,b,c

---

### 1. Which of the following parameters are used to control the complexity or structure of estimators in a Scikit-Learn BaggingClassifier?
- a. n_estimators to specify the number of base estimator
- b. max_samples to control the number of samples to draw from the dataset for training each base estimator
- c. learning_rate to scale down the contribution of each bagging tree
- d. bootstrap to define if samples are drawn with or without replacement

**Respuesta: a, b, d.** BaggingClassifier no tiene learning_rate: ese parámetro es de Boosting.

### 2. Which of the following statements about AdaBoost (Adaptive Boosting) are correct?
- a. It trains predictors sequentially
- b. By default in Scikit-Learn, the weak learners are Support Vector Machines (SVM)
- c. Predictors in AdaBoost have different voting weights depending on their overall accuracy
- d. It increases the relative weight of misclassified training instances after each iteration

**Respuesta: a, c, d.** Por defecto, AdaBoost en scikit-learn usa árboles de profundidad 1 (stumps), no SVM.

### 3. If you want to use a Support Vector Machine inside a Soft Voting Classifier (SVC) in Scikit-Learn, you must:
- a. Use SVC only as a hard voter because it never outputs probabilities
- b. Initialize the SVC estimator with probability=True
- c. Ensure the estimator has a predict_proba() method
- d. Convert the target labels to probabilities manually

**Respuesta: b, c.** Con probability=True, SVC tiene predict_proba() (lo calcula con validación cruzada interna).

### 4. How does Gradient Boosting correct the errors of predecessor models?
- a. By sequentially fitting the new predictor to the residual errors (residuals) made by the previous predictor
- b. By adjusting the input feature representation before training the next model
- c. By running multiple independent Gradient Boosting networks in parallel
- d. By increasing the instance weights of misclassified instances like AdaBoost

**Respuesta: a.** Cambiar los pesos de las instancias mal clasificadas (d) es lo que hace AdaBoost, no Gradient Boosting.

### 5. Which of the following conditions help ensemble methods work best?
- a. The base predictors should be as independent from one another as possible
- b. Training base predictors using very different algorithms increases the diversity of errors they make, which benefits the ensemble
- c. The predictors must be trained sequentially in all types of ensembles
- d. The base predictors should all use identical algorithms and hyper-parameters

**Respuesta: a, b.** Los ensembles funcionan mejor cuando los modelos cometen errores distintos. Bagging entrena en paralelo, y modelos idénticos no aportan diversidad.

### 6. What are the differences between Hard Voting and Soft Voting?
- a. Hard voting aggregates predictions using a majority vote of predicted class labels
- b. Soft voting predicts the class with the highest class probability averaged over all individual classifiers
- c. Hard voting requires more training samples than soft voting
- d. Soft voting can only be used if all individual classifiers can estimate class probabilities (i.e., have predict_proba())

**Respuesta: a, b, d.** La c no tiene base: la diferencia es cómo se combinan las predicciones, no la cantidad de datos.

### 7. The learning rate hyperparameter in Gradient Boosting:
- a. Determines the speed of convergence when searching for features
- b. Controls the contribution of each weak learner in the final ensemble
- c. Directly controls the maximum depth (max_depth) of individual trees
- d. Works in range (0.0, 1.0] as a shrinkage technique to prevent overfitting

**Respuesta: b, d.** El learning rate escala la contribución de cada árbol (shrinkage). La profundidad se controla con max_depth.

### 8. What are the typical weak learners utilized in standard AdaBoost and Gradient Boosting implementations?
- a. High-variance deep Decision Trees
- b. Decision Stumps (Decision Trees with a depth of 1)
- c. Shallow Decision Trees
- d. Support Vector Machines (SVM) with radial basis function (RBF) kernels

**Respuesta: b, c.** Por defecto, AdaBoost usa stumps (max_depth=1) y GradientBoosting usa árboles poco profundos (max_depth=3).

### 9. Which of the following statements comparing standard Bagging Decision Trees and Random Forest Classifiers are correct?
- a. Random Forest can only use deep decision trees, while Bagging can only use decision stumps
- b. Standard Bagging algorithms search through all available features at each split, unlike Random Forest
- c. Random Forest introduces additional randomness by searching for the best feature among a random subset of features when splitting a node
- d. Both ensembles train their decision trees sequentially, correcting predecessor errors

**Respuesta: b, c.** Ninguno de los dos se entrena en secuencia: eso es Boosting.

### 10. In Bagging (Bootstrap Aggregating):
- a. Aggregation typically uses the statistical mode (most frequent prediction) for classification
- b. Aggregation typically reduces the variance of the overall model compared to a single base estimator
- c. Predictors are trained in parallel on different random subsets of the training set sampled with replacement
- d. Predictors are trained sequentially, where each model corrects its predecessor

**Respuesta: a, b, c.** La d describe Boosting.
