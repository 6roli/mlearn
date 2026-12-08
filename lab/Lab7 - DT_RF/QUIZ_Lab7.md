# Quiz-Lab7: Decision Trees y Random Forests

Preguntas del quiz de Moodle (jueves 03/12/2026) con las respuestas que se dieron entonces.

**Respuestas:** 1. a,c  2. a,b,c  3. b,d  4. d  5. b  6. c,d  7. a,c,d  8. a

---

### 1. Which of the following statements about decision trees implemented in scikit-learn are correct? Select all that apply.
- a. Decision trees are not suitable for handling categorical data
- b. Decision trees are inherently resistant to overfitting
- c. Decision trees cannot handle missing values in the input features
- d. Decision trees never require pruning

**Respuesta: a, c.** Duda: desde scikit-learn 1.3 los árboles sí aceptan valores que faltan (NaN); si el quiz sigue esa versión, sería solo **a**. La b y la d son falsas: los árboles sobreajustan fácilmente.

### 2. Which of the following parameter changes would help prevent a Decision Tree from overfitting the training data? Select all that apply.
- a. Decreasing max_leaf_nodes
- b. Increasing min_samples_split
- c. Increasing min_samples_leaf
- d. Increasing max_depth

**Respuesta: a, b, c.** Todas limitan el crecimiento del árbol; aumentar max_depth hace lo contrario.

### 3. Which criterion is used in scikit-learn's DecisionTreeClassifier for splitting nodes? Select all that apply.
- a. Mutual Information
- b. Entropy
- c. Mean squared error
- d. Gini impurity

**Respuesta: b, d.** criterion = 'gini' (por defecto), 'entropy' o 'log_loss'. MSE es de DecisionTreeRegressor.

### 4. What is an advantage of using Random Forest over a single decision tree? Select all that apply.
- a. Higher computational speed
- b. Requires less data for training
- c. Easier to interpret
- d. Less prone to overfitting

**Respuesta: d.** Un RF es más lento y menos interpretable que un árbol.

### 5. How do Random Forest models address the limitations of individual decision trees? Select all that apply.
- a. Increasing the dataset size
- b. Combining multiple decision trees to improve accuracy
- c. Simplifying complex decision trees
- d. Reducing the number of features in the dataset

**Respuesta: b.** El bootstrap no aumenta el dataset y el submuestreo de variables es por split, no elimina variables del dataset.

### 6. How does a Random Forest prevent overfitting? Select all that apply.
- a. By training multiple decision trees on random subsets of the data and then averaging their predictions to obtain the final prediction, which helps to increase the variance and improve the generalization performance of the forest
- b. By randomly selecting a subset of features to split each node of the decision tree, which helps to increase the correlation between the trees and improve the diversity of the forest
- c. By randomly selecting a subset of features to split each node of the decision tree, which helps to reduce the correlation between the trees and improve the diversity of the forest
- d. By training multiple decision trees on random subsets of the data and then averaging their predictions to obtain the final prediction, which helps to reduce the variance and improve the generalization performance of the forest

**Respuesta: c, d.** Promediar **reduce** la varianza y el sorteo de variables **reduce** la correlación entre árboles (a y b dicen lo contrario).

### 7. How does a Random Forest handle the issue of overfitting compared to a single decision tree? Select all that apply.
- a. By averaging the predictions of diverse individual trees, Random Forest significantly reduces the model's overall variance
- b. A Random Forest always maintains lower training error than a single decision tree, automatically guaranteeing zero generalization error
- c. Random Forest limits overfitting by training each individual tree on a bootstrap sample of the dataset rather than the entire dataset
- d. Random Forest restricts the features evaluated at each split, decorrelating the trees and preventing dominant features from causing overfitting across the entire ensemble

**Respuesta: a, c, d.** La b es absurda ("always", "zero generalization error").

### 8. What is the role of feature randomization in a Random Forest? Select all that apply.
- a. It forces the algorithm to consider less dominant features that might otherwise be ignored by a standard greedy decision tree
- b. It assigns equal importance to all features in the dataset
- c. It ensures that each decision tree is trained on a different subset of features
- d. It selects the most important features for training each decision tree

**Respuesta: a.** Duda en la c: en scikit-learn las variables se sortean en **cada split**, no una vez por árbol, por eso no se marcó; hay quien la da por buena.
