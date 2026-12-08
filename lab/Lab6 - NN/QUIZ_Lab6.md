# Quiz-Lab6: Neural Networks (MLP)

Preguntas del quiz de Moodle (jueves 26/11/2026) con las respuestas que se dieron entonces. La pregunta 5 no se llegó a copiar.

**Respuestas:** 1. a,c,d  2. b,d  3. b,c  4. b,c,d  5. ?  6. b,c  7. b,d  8. b,c,d  9. b,d

---

### 1. What are the reasons for using MinMaxScaler in the pipeline before training the MLP on MNIST?
- a. It helps avoid numerical underflow or overflow issues during backpropagation.
- b. The default activation function relu only works if the inputs are strictly positive.
- c. Standardizing/scaling features to a range like [0,1] prevents features with larger ranges from dominating the gradient updates.
- d. Neural networks converge much faster and are more stable when input features are scaled.

**Respuesta: a, c, d.** La b es falsa (ReLU acepta cualquier entrada). Duda: la c es cierta en general, pero en MNIST todos los píxeles tienen el mismo rango (0–255); la razón de fondo es la d.

### 2. Why do we apply the .reshape((-1, 28 * 28)) transformation to the MNIST dataset before training the scikit-learn MLP?
- a. To reduce the memory usage and compress the dataset.
- b. To flatten each 28×28 image matrix into a single 1D vector of 784 pixel features.
- c. To automatically normalize the gray-scale values between 0 and 1.
- d. Because scikit-learn's MLPClassifier expects a 2D array of shape (n_samples, n_features) rather than 3D image tensors (n_samples, 28, 28).

**Respuesta: b, d.** reshape no comprime ni normaliza.

### 3. When using the SGD solver, what is the effect of the initial learning rate when comparing the constant and invscaling learning rate schedules?
- a. The initial learning rate has no impact on the behavior of invscaling.
- b. By setting a significantly higher initial learning rate specifically for invscaling, we can compensate for its progressive decay, enabling faster convergence towards a similar or even lower final error rate.
- c. If both schedules use the exact same small initial learning rate, the invscaling schedule will typically converge slower and yield worse final training errors because the learning rate decays too quickly.
- d. Under the same initial learning rate, the invscaling schedule always converges faster than the constant schedule because it dynamically increases step sizes.

**Respuesta: b, c.** En el lab, invscaling con la misma tasa inicial casi no aprendió (train 30 %). invscaling reduce la tasa, no la aumenta (d falsa).

### 4. After training GridSearchCV, how can you identify the best combination of hyperparameters from the generated DataFrame cv_results?
- a. By selecting the configuration that has the highest mean_fit_time.
- b. By checking the rank_test_score column and finding the row with value 1.
- c. By directly accessing grid_search.best_params_
- d. By looking for the row with the highest value in the mean_test_score column

**Respuesta: b, c, d.** Duda: la c no sale "del DataFrame"; si se lee al pie de la letra podría no contar.

### 5. (No se copió)

### 6. For the MLP configured with hidden_layer_sizes=(10,) trained on the 4-gaussian 2D toy dataset (2 input features, binary target with 1 output), what are the shapes of the weight matrices and bias vectors?
- a. clf.coefs_[1] has shape (1, 10)
- b. clf.coefs_[0] has shape (2, 10)
- c. clf.intercepts_[0] has shape (10,)
- d. clf.intercepts_[1] has shape (10, 1)

**Respuesta: b, c.** coefs_[0]: (2, 10), coefs_[1]: (10, 1), intercepts_[0]: (10,), intercepts_[1]: (1,).

### 7. How does the Multi-Layer Perceptron (MLP) solve the non-linearly separable problem without manual feature engineering?
- a. It uses the PolynomialFeatures preprocessor internally by default.
- b. The hidden layer automatically projects the input data into a new representation space where the classes become linearly separable.
- c. The hidden neurons learn non-linear decision boundaries individually, which are then combined by the output neuron.
- d. Backpropagation dynamically adjusts the weight matrices (coefs_) and biases (intercepts_) to construct useful intermediate features.

**Respuesta: b, d.** La c es la trampa: cada neurona oculta por sí sola define una frontera **lineal**; la curva aparece al combinarlas.

### 8. When comparing the different learning strategies and solvers for the MNIST dataset in this lab, which of the following statements are TRUE?
- a. Standard SGD with momentum=0 is expected to outperform Adam and SGD with momentum in both convergence speed and final training loss under equal learning rates.
- b. The Adam optimizer utilizes unbiased mean and correlation estimation of the gradient, allowing it to adapt the learning rate for each parameter and often converge faster than standard SGD.
- c. The 'invscaling' learning rate schedule gradually decreases the learning rate at each step, which can help find a more stable minimum compared to a 'constant' learning rate that might overshoot.
- d. Standard SGD without momentum typically converges slower than SGD with momentum or Nesterov's momentum.

**Respuesta: b, c, d.** Duda en la c: en teoría es cierta ("can help"), pero en el lab invscaling salió peor. En la b, "correlation" debería ser "varianza" (2.º momento), pero la idea es la de Adam.

### 9. In Part 1, you observed that the training of MLPClassifier with hidden_layer_sizes=(10,) stopped before reaching max_iter=500. Why did this happen?
- a. The loss reached absolute zero.
- b. The solver converged to a local minimum or stable state where updates became negligible.
- c. The learning rate dynamically decreased to zero.
- d. The training loss did not improve by at least tol for n_iter_no_change consecutive epochs.

**Respuesta: b, d.** Criterio de sklearn: sin mejora ≥ tol (1e-4) durante n_iter_no_change (10) épocas; en el lab paró en la época 209. La loss quedó en ≈0,11 (a falsa) y con learning_rate='constant' la tasa no cambia (c falsa).
