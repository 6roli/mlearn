# Lab1_parte1_estudio.pdf

## Page 1

Machine Learning from Data

Lab 1: MAP and Gaussian data - Part 1

2021-2023 - Veronica Vilaplana - GPI @ IDEAI Research group



NOTA AÑADIDA POR CODEX

El contenido suministrado por la asignatura se conserva a continuación, en su orden
original, con las salidas de una ejecución. Toda explicación o código que yo añado está
marcado AÑADIDO POR CODEX. Al terminar el contenido original hay un apéndice con las
ejecuciones adicionales que pide el report.



In [1] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  import numpy as np
  np.random.seed(5)  # Reproducir también el barajado, además de la semilla original.


Classification criteria based on maximizing the posterior
probability

Part1: Linear and quadratic discriminant classifiers on
Gaussian data

In this first part we will work on a classification problem using synthetic data corresponding
to two classes and three features per class. Features are statistically independent and
will be characterized by their covariance matrices following Case1 studied in class: same
                                                      2covariance matrix following this expression: C = σ I

In [2] · Código original · celda 4

  import pandas as pd             #import pandas with the alias pd
  import numpy as np              #import numpy with the alias np
  import seaborn as sns           #import seaborn with the alias sns
  import scipy.stats as ss
  import scipy as sp
  import matplotlib.pyplot as plt #import matplotlib.pyplot with the alias plt

## Page 2

1. Data generation

Parameter initialization

The parameter σ will be derived from the desired SNR, given as input:

In [3] · Código original · celda 7

  # Input a SNR value (3, 0, -3, 10):
  SNR = 3



In [4] · Código original · celda 8

  dist=1.       #distance between means
  n_classes = 2
  n_samples = 1000;
  n_feat = 3
  # M_Means matrix containing the two mean vectors
  M_Means = 0.5 * dist * np.array([[1, 1, 1],[-1,-1,-1]]) / np.sqrt(n_feat)



In [5] · Código original · celda 9

  # Energy computation
  energy = 0
  for i in range(0,n_classes):
    energy = energy + np.dot(M_Means[i],M_Means[i])
  energy = energy / n_classes



In [6] · Código original · celda 10

  # Noise variance computation
  SNR = 10 ** (SNR/10)
  sig = energy / SNR
  sig = sig / n_feat



In [7] · Código original · celda 11

  # Covariance matrix
  M_covar = np.zeros(shape=(2,3,3))
  sigma = sig * np.array([1,1])
  for i in range(0,n_classes):
    M_covar[i,:,:] = sigma[i] * np.eye(N=n_feat,M=n_feat)



In [8] · Código original · celda 12

  print(sigma)
  print(M_covar)


[0.0417656 0.0417656]
[[[0.0417656 0.        0.       ]
  [0.        0.0417656 0.       ]
  [0.        0.        0.0417656]]

## Page 3

[[0.0417656 0.        0.       ]
  [0.        0.0417656 0.       ]
  [0.        0.        0.0417656]]]

Dataset generation

Random Generation: The Numpy class Generator exposes a number of methods for
generating random numbers drawn from a variety of probability distributions.

random.default_rng is the recommended constructor for the random number class
Generator. The parameter seed specifies a seed so that we have reproducible results.

random.Generator.multivariate_normal draws random samples from a multivariate normal
distribution.

In [9] · Código original · celda 14

  from numpy.random import default_rng
  # initialize with a seed such that every execution will raise same random sequences of results
  rng = default_rng(seed=5)



In [10] · Código original · celda 15

  # Dataset Generation
  # labels is a 1D array with 0-1 int labels
  # xdata is a 2D array (columns = features, rows= samples) with random numbers
  xdata = np.empty((0,n_feat), float)
  labels = np.empty((0), int)
  for i in range(0,n_classes):
    ydata = rng.multivariate_normal(mean=M_Means[i,:], cov= M_covar[i,:,:], size= n_samples)
    ylabels = i * np.ones((n_samples),dtype=int)
    xdata = np.append(xdata, ydata, axis=0)
    labels = np.append(labels, ylabels, axis=0)


Histograms

We plot histograms per feature and class

In [11] · Código original · celda 17

  # itererate over the classes and features
  # extract the data and plot a separated plot with the histogram
  from scipy.stats import norm

  fig, ax = plt.subplots(figsize=(10,10), nrows= 3, ncols=2)
  fig.suptitle('Histograms per class and feature', fontsize=14)
  fig.subplots_adjust(hspace=0.8, wspace=0.4)
  for idfeat in range(0, n_feat):
    for idclass in range(0, n_classes):
      #extract data
      index = labels== idclass
      xd = xdata[index,idfeat]
      iax = 2 * idfeat + idclass + 1

## Page 4

plt.subplot(3,2,iax)
      # sns.distplot(xd, fit=norm, kde=False)
      sns.histplot(xd,  kde=True)

      plt.title('Class %d' %idclass, fontsize=8)
      plt.xlabel('Feature %d' %idfeat, fontsize=8)
      plt.axis('auto')

  plt.show()





Scatter plots

Then, we shuffle the data, create a dataframe and plot 2D and 3D scatter plots.

## Page 5

In [12] · Código original · celda 19

  # shuffle data (xdata and labels, same order)
  rp = np.random.permutation(len(xdata))
  xdatas = xdata[rp]
  xlabs  = labels[rp]

  # create dataframe
  xd = pd.DataFrame(xdatas,columns=['feat1','feat2','feat3'])
  xl = pd.DataFrame(xlabs,columns=['class'])
  xdl = xd.join(xl)
  #check dataframe
  xdl.head()



          feat1       feat2       feat3  class

 0  0.184672   0.613791   0.126803   0

 1  -0.010890  -0.106756  0.056104   1

 2  -0.208582  -0.410642  -0.823857  1

 3  -0.356656  -0.018225  -0.157826  1

 4  0.194961   -0.012342  0.323853   0

2D Scatter Plot

In [13] · Código original · celda 21

  # scatter plot shuffled data
  sns.pairplot(xdl,hue='class');
  plt.draw()

## Page 6

3D Scatter Plot

In [14] · Código original · celda 23

  # 3D scatter plot
  fig = plt.figure(figsize = (10,7))
  ax = plt.axes(projection ="3d")
  col = ['tab:blue','tab:orange']
  for idclass in range(0, n_classes):
    # Creating plot class 0
    idx = xlabs==idclass
    ax.scatter3D(xdatas[idx,0], xdatas[idx,1], xdatas[idx,2], color = col[idclass], label='class
  %d' %idclass,alpha=0.5);

  plt.title("simple 3D scatter plot")
  plt.legend()
  plt.show()

## Page 7

2. Introduction to Scikit-Learn

Scikit-learn is an open source machine learning library that supports supervised and
unsupervised learning. It also provides various tools for model fitting, data preprocessing,
model selection and evaluation, and many other utilities.

Scikit-Learn is characterized by a clean, uniform API, and a very useful and complete online
documentation. A benefit of this uniformity is that once you understand the basic use and
syntax of Scikit-Learn for one type of model, switching to a new model or algorithm is
straightforward.

We will see how to represent data in Scikit-learn and then a brief introduction to the
Estimator API.

## Page 8

Data representation

The best way to think about data within Scikit-Learn is in terms of tables of data. A basic
table is a two-dimensional grid, in which the rows represent individual elements or samples
of the dataset, and the columns represent features or quantities related to each of these
elements.

The Features matrix

The information is therefore organized in a two-dimensional numerical array or matrix, the
features matrix. It is assumed to be two-dimensional, with shape [n_samples, n_features],
and is usually contained in a NumPy array or a Pandas DataFrame.

The rows correspond to individual objects or samples described by the datset, and the
columns refer to features, distinct observations that describe each sample quantitatively
(real values, boolean or discrete values).

The target array

We also generally work with a label or target array, which is usually one-dimensional, with
length n_samples, and it is typically contained in a NumPy array or a Pandas Series, with
continuous numerical values or discrete clases or labels. In the labs we will primarily work
with one-dimensional target arrays. The target array contains the quantity we want to predict
from the data: in statistical terms, it is the dependent variable.

Estimator API

The Estimator API is one of the main APIs implemented by Scikit-learn. It provides a
consistent interface for a wide range of ML applications that’s why all machine learning
algorithms in Scikit-Learn are implemented via Estimator API. The object that learns from
the data (fitting the data) is an estimator. It can be used with any of the algorithms like
classification, regression, clustering or even with a transformer, that extracts useful features
from raw data.

Typically, the steps for using the Scikit-Learn estimator API are the following:

   1. Choose a class of model by importing the appropriate estimator class from Scikit-
     Learn.

   2. Choose model hyperparameters by instantiating this class with desired values.

   3. Arrange data into a features matrix and target vector following the discussion above.

   4. Fit the model to the data by calling the fit() method of the model instance.
   5. Apply the Model to new data:

## Page 9

For supervised learning, often we predict labels for unknown data using the
          predict() method.

          For unsupervised learning, we often transform or infer properties of the data
          using the transform() or predict() method.

3. Linear and Quadratic Discriminant Analysis

(from https://scikit-learn.org/stable/modules/lda_qda.html)

Linear Discriminant Analysis (LinearDiscriminantAnalysis) and Quadratic Discriminant
Analysis (QuadraticDiscriminantAnalysis) are two classic classifiers, with, as their names
suggest, a linear and a quadratic decision surface, respectively.

These classifiers are attractive because they have closed-form solutions that can be easily
computed, are inherently multiclass, have proven to work well in practice, and have no
hyperparameters to tune.

Both LDA and QDA can be derived from simple probabilistic models which model the class
conditional distribution of the data P(X∣y = k) for each class k. Predictions can then be
obtained by using Bayes’ rule, for each training sample x ∈Rd

                       P(x∣y = k)P(y = k)     P(x∣y = k)P(y = k)





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             ​                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              ​         P(y = k∣x) =            =





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            ​                            P(x)        ∑l P(x∣y = l) ⋅P(y = l)

where

                             1             1               t  −1           P(x∣y = k) =                                   exp −  ​(x −μ k ​) Σ k  ​(x −μ k ​)                                       d/2     1/2        ​                         (2π)  ∣Σ k ​∣    (  2             )

and we select the class k which maximizes this posterior probability.

QDA

According to the model above, the log of the posterior is:

     log P(y = k∣x) = log P(x∣y = k) + log P(y = k) + Cst





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      ​                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        ​                     1                                1               t  −1


                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        ​           = −  log ∣Σ k ​∣−   ​(x −μ k ​) Σ k  ​(x −μ k ​) + log P(y = k) + Cst,                     2          2

where the constant term Cst corresponds to the denominator P(x) , in addition to other
constant terms from the Gaussian. The predicted class is the one that maximises this log-
posterior.

## Page 10

LDA

LDA is a special case of QDA, where the Gaussians for each class are assumed to share





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               ​the same covariance matrix Σ k = Σ for all k . This reduces the log posterior to:

                          1               t  −1           log P(y = k∣x) = −  ​(x − μ k ​) Σ  (x − μ k ​) + log P(y = k) + Cst.
                          2

                            t  −1The term (x −μ k ​) Σ  (x − μ k ​) corresponds to the Mahalanobis Distance between the
sample x and the mean μ ​k.

The Mahalanobis distance tells how close x is from μ ​k, while also accounting for the
variance of each feature. We can thus interpret LDA as assigning x to the class whose
mean is the closest in terms of Mahalanobis distance, while also accounting for the class
prior probabilities.

Fit and evaluate a linear and a quadratic classifier

   1. First we will train the classifiers (using the fit method)

   2. Then, we make the predictions (predict) and compute error, confusion matrices and
     the ROC curve on the training data

The sklearn.metrics module implements functions assessing prediction error for specific
purposes.

In [15] · Código original · celda 28

  # Create a linear discriminant analysis classifier
  from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
  from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis
  from sklearn.metrics import accuracy_score
  from sklearn.metrics import roc_curve
  from sklearn.metrics import confusion_matrix
  from sklearn.metrics import RocCurveDisplay


  X_train = xdatas
  y_train = xlabs

  # Linear Discriminant Analysis
  lda = LinearDiscriminantAnalysis(solver="svd",store_covariance=True)
  ldamodel = lda.fit(X_train, y_train)
  y_tpred_lda = ldamodel.predict(X_train)

  print('LDA model priors:',ldamodel.priors_)
  print('LDA model means:',ldamodel.priors_)
  print('LDA models covariance:', ldamodel.covariance_)


  linear_error = 1. - accuracy_score(y_train,y_tpred_lda)
  print('LDA error: %f' %linear_error)
  print('LDA confusion matrix:')
  print(confusion_matrix(y_train,y_tpred_lda))

## Page 11

# Quadratic Discriminant Analysis
  qda = QuadraticDiscriminantAnalysis(store_covariance=True)
  qdamodel = qda.fit(X_train, y_train)
  y_tpred_qda = qdamodel.predict(X_train)

  print('QDA model priors:',qdamodel.priors_)
  print('QDA model means:',qdamodel.priors_)
  print('QDA models covariances:', qdamodel.covariance_)

  qda_error = 1. - accuracy_score(y_train,y_tpred_qda)
  print('QDA error: %f' %qda_error)
  print('QDA confusion matrix:')
  print(confusion_matrix(y_train,y_tpred_qda))


LDA model priors: [0.5 0.5]
LDA model means: [0.5 0.5]
LDA models covariance: [[ 0.04104051  0.00074874 -0.00176448]
 [ 0.00074874  0.04296684  0.00110801]
 [-0.00176448  0.00110801  0.04242311]]
LDA error: 0.008500
LDA confusion matrix:
[[990  10]
 [  7 993]]
QDA model priors: [0.5 0.5]
QDA model means: [0.5 0.5]
QDA models covariances: [array([[ 0.04054172,  0.0026893 , -0.00195   ],
       [ 0.0026893 ,  0.04332361,  0.0008884 ],
       [-0.00195   ,  0.0008884 ,  0.04059503]]), array([[ 0.0415393 , -0.00119182,
-0.00157895],
       [-0.00119182,  0.04261007,  0.00132761],
       [-0.00157895,  0.00132761,  0.04425119]])]
QDA error: 0.008500
QDA confusion matrix:
[[990  10]
 [  7 993]]


NOTA AÑADIDA POR CODEX

El código original imprime priors_ en las líneas tituladas “model means”. Se ha conservado
tal cual: esos valores son probabilidades previas, no medias. Las medias se consultan con
ldamodel.means_ y qdamodel.means_. Esta errata de impresión no afecta al entrenamiento.


Plot the ROC curves (on the training set)

In [16] · Código original · celda 30

  fig, ax = plt.subplots(figsize=(10,4), nrows=1, ncols=2)
  ldaroc = RocCurveDisplay.from_estimator(ldamodel,X_train,y_train, ax=ax[0])
  ax[0].set_title('Linear discriminant classifier')
  qdaroc = RocCurveDisplay.from_estimator(qdamodel,X_train,y_train, ax=ax[1])
  ax[1].set_title('Quadratic discriminant classifier')
  plt.show()

## Page 12

Mahalanobis distance (on the training set)

In [17] · Código original · celda 32

  def mahalanobis(x=None, data=None, cov=None):
    x_minus_mu = x - np.mean(data)
    if not cov:
      cov = np.cov(data.T)
    inv_covmat = sp.linalg.inv(cov)
    left_term = np.dot(x_minus_mu, inv_covmat)
    mahal = np.dot(left_term, x_minus_mu.T)
    return mahal.diagonal()

  xdata0 = X_train[y_train==0]
  xdata1 = X_train[y_train==1]

  md01 = mahalanobis(x = xdata0, data = xdata1)
  mdist01 = np.mean(md01)
  print(mdist01)

  md10 = mahalanobis(x = xdata1, data = xdata0)
  mdist10 = np.mean(md10)
  print(mdist10)


26.886829216197853
26.72582894831203


NOTA AÑADIDA POR CODEX

La función original devuelve distancias cuadradas y usa np.mean(data), una media
escalar. Se conserva su código y su salida. Al final se añade, con otro nombre, el cálculo
usando la media de cada variable (axis=0) para distinguir ambos resultados.

## Page 13

Performance on a fresh test set

An unbiased evaluation of a model fit on the traing data can be obtained by evaluating the
model on an independent test set. In this exercise, since the model is trained on randomly
generated samples, we do not expect big differences in performance if we test the model on
a test set obtained following the same procedure used for creating the training set. Let's
check this.

   1. We create a test set with 1000 samples per class, with the same distribution as the
      training data.

   2. And test the linear and quadratic classifiers (trained with the training data), compute
     confusion matrices, error and ROC curves

Test Set Generation

In [18] · Código original · celda 35

  # Test Set Generation
  # labels is a 1D array with 0-1 int labels
  # xdata is a 2D array (columns = features, rows= samples) with random numbers
  X_test = np.empty((0,n_feat), float)
  y_test = np.empty((0), int)
  for i in range(0,n_classes):
    ydata = rng.multivariate_normal(mean=M_Means[i,:], cov= M_covar[i,:,:], size= n_samples)
    ylabels = i * np.ones((n_samples),dtype=int)
    X_test = np.append(X_test, ydata, axis=0)
    y_test = np.append(y_test, ylabels, axis=0)

  # shuffle data
  rp = np.random.permutation(len(X_test))
  X_test = X_test[rp]
  y_test  = y_test[rp]


Test Set Performance and ROC curves

In [19] · Código original · celda 37

  # Test classifiers, compute confusion matrices, error and plot ROC curves

  # LDA
  y_test_lda = ldamodel.predict(X_test)
  linear_error = 1. - accuracy_score(y_test,y_test_lda)
  print('LDA error: %f' %linear_error)
  print('LDA confusion matrix:')
  print(confusion_matrix(y_test,y_test_lda))

  # QDA
  y_test_qda = qdamodel.predict(X_test)
  qda_error = 1. - accuracy_score(y_test,y_test_qda)
  print('QDA error: %f' %qda_error)
  print('QDA confusion matrix:')
  print(confusion_matrix(y_test,y_test_qda))

## Page 14

LDA error: 0.009500
LDA confusion matrix:
[[992   8]
 [ 11 989]]
QDA error: 0.010000
QDA confusion matrix:
[[992   8]
 [ 12 988]]

In [20] · Código original · celda 38

  # ROC curves
  fig, ax = plt.subplots(figsize=(10,4), nrows=1, ncols=2)
  ldaroc = RocCurveDisplay.from_estimator(ldamodel,X_test,y_test, ax=ax[0])
  ax[0].set_title('Linear discriminant classifier')
  qdaroc = RocCurveDisplay.from_estimator(qdamodel,X_test,y_test, ax=ax[1])
  ax[1].set_title('Quadratic discriminant classifier')
  plt.show()





Mahalanobis distance on test set

In [21] · Código original · celda 40

  xdata0 = X_test[y_test==0]
  xdata1 = X_test[y_test==1]

  md01 = mahalanobis(x = xdata0, data = xdata1)
  mdist01 = np.mean(md01)
  print(mdist01)

  md10 = mahalanobis(x = xdata1, data = xdata0)
  mdist10 = np.mean(md10)
  print(mdist10)


26.46271472962466
26.82570658822263

## Page 15

NOTA AÑADIDA POR CODEX

APÉNDICE AÑADIDO — Ejecuciones del report Q2 a Q5.

La ejecución original anterior corresponde a SNR = 3 dB. Las tres ejecuciones siguientes
cambian la SNR a 0, −3 y −10 dB y repiten el mismo entrenamiento y test independiente
(1000 muestras por clase en cada conjunto). Los valores SNR de las celdas originales se
conservan. Las ROC y las matrices que siguen son de TEST.



In [22] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  # Ejecuciones adicionales del mismo experimento para Q2 a Q5.
  # El bloque original anterior permanece sin cambios.
  from sklearn.metrics import roc_auc_score

  def distancia_cuadrada_corregida(x, referencia):
      # Media por variable: corrección explicada, sin sustituir la función original.
      z = x - referencia.mean(axis=0)
      C = np.cov(referencia.T, ddof=1)
      return np.einsum('ij,ij->i', z, np.linalg.solve(C, z.T).T).mean()

  def ejecutar_parte1(snr_db):
      rng_local = np.random.default_rng(5)
      shuffle = np.random.RandomState(5)
      medias = 0.5 * np.array([[1,1,1],[-1,-1,-1]]) / np.sqrt(3)
      C = (0.25 / (10**(snr_db/10)) / 3) * np.eye(3)
      y = np.repeat([0,1], 1000)
      def generar():
          X = np.vstack([rng_local.multivariate_normal(m, C, 1000) for m in medias])
          orden = shuffle.permutation(len(X))
          return X[orden], y[orden]
      Xtr, ytr = generar()
      Xte, yte = generar()
      modelos = [LinearDiscriminantAnalysis(solver='svd', store_covariance=True),
                 QuadraticDiscriminantAnalysis(store_covariance=True)]
      resultado = {'snr_db': snr_db}
      fig, axs = plt.subplots(1, 2, figsize=(10, 4))
      for nombre, modelo, ax in zip(['LDA','QDA'], modelos, axs):
          modelo.fit(Xtr, ytr)
          pred = modelo.predict(Xte)
          err = 1 - accuracy_score(yte, pred)
          cm = confusion_matrix(yte, pred)
          auc = roc_auc_score(yte, modelo.decision_function(Xte))
          resultado[nombre.lower()+'_error'] = float(err)
          print(f'{nombre} | SNR={snr_db} dB | error TEST={err:.4f} | AUC={auc:.6f}')
          print('Matriz de confusión (filas reales, columnas predichas):')
          print(cm)
          RocCurveDisplay.from_estimator(modelo, Xte, yte, ax=ax, name=nombre)
          ax.set_title(nombre)
      fig.suptitle(f'ROC sobre TEST · SNR {snr_db} dB')
      fig.tight_layout()
      plt.show()
      x0, x1 = Xte[yte==0], Xte[yte==1]
      print('Mahalanobis ORIGINAL (media de distancias cuadradas):')
      print('0 a 1:', float(np.mean(mahalanobis(x=x0, data=x1))))
      print('1 a 0:', float(np.mean(mahalanobis(x=x1, data=x0))))

## Page 16

print('Mahalanobis CORREGIDO (media por variable, función añadida):')
      print('0 a 1:', float(distancia_cuadrada_corregida(x0, x1)))
      print('1 a 0:', float(distancia_cuadrada_corregida(x1, x0)))
      return resultado



NOTA AÑADIDA POR CODEX

Complemento de Q5 para la ejecución original de 3 dB. La tabla del report resuelto usa
la media por variable. La salida original se conserva arriba y aquí se muestra el cálculo
corregido, sin reemplazar la función de la asignatura.



In [23] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  print('Medias reales de los modelos:')
  print('LDA:', ldamodel.means_)
  print('QDA:', qdamodel.means_)
  x0, x1 = X_test[y_test==0], X_test[y_test==1]
  print('SNR 3 dB · D² corregida 0 a 1:', distancia_cuadrada_corregida(x0,x1))
  print('SNR 3 dB · D² corregida 1 a 0:', distancia_cuadrada_corregida(x1,x0))


Medias reales de los modelos:
LDA: [[ 0.29176912  0.2967645   0.29196787]
 [-0.2844581  -0.28867987 -0.27971449]]
QDA: [[ 0.29176912  0.2967645   0.29196787]
 [-0.2844581  -0.28867987 -0.27971449]]
SNR 3 dB · D² corregida 0 a 1: 26.47928369768203
SNR 3 dB · D² corregida 1 a 0: 26.823923163033665


NOTA AÑADIDA POR CODEX

Ejecución adicional — SNR = 0 dB.

Mismo modelo generador, mismas medias, misma semilla y mismo tamaño de train/test.
Solo cambia el ruido mediante la SNR. Se muestran errores, matrices de confusión, ROC y
las dos versiones de Mahalanobis. A menor SNR, observa el aumento del error y cómo la
ROC se acerca a la diagonal.



In [24] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  resultado_snr_0 = ejecutar_parte1(0)


LDA | SNR=0 dB | error TEST=0.0425 | AUC=0.992320
Matriz de confusión (filas reales, columnas predichas):
[[956  44]
 [ 41 959]]
QDA | SNR=0 dB | error TEST=0.0425 | AUC=0.992313
Matriz de confusión (filas reales, columnas predichas):

## Page 17

[[956  44]
 [ 41 959]]





Mahalanobis ORIGINAL (media de distancias cuadradas):
0 a 1: 14.791811776732542
1 a 0: 15.055740484106042
Mahalanobis CORREGIDO (media por variable, función añadida):
0 a 1: 14.805438863903042
1 a 0: 15.055335801685965


NOTA AÑADIDA POR CODEX

Ejecución adicional — SNR = -3 dB.

Mismo modelo generador, mismas medias, misma semilla y mismo tamaño de train/test.
Solo cambia el ruido mediante la SNR. Se muestran errores, matrices de confusión, ROC y
las dos versiones de Mahalanobis. A menor SNR, observa el aumento del error y cómo la
ROC se acerca a la diagonal.



In [25] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  resultado_snr_menos3 = ejecutar_parte1(-3)


LDA | SNR=-3 dB | error TEST=0.1110 | AUC=0.957424
Matriz de confusión (filas reales, columnas predichas):
[[881 119]
 [103 897]]
QDA | SNR=-3 dB | error TEST=0.1110 | AUC=0.957379
Matriz de confusión (filas reales, columnas predichas):
[[881 119]
 [103 897]]

## Page 18

Mahalanobis ORIGINAL (media de distancias cuadradas):
0 a 1: 8.921745654993641
1 a 0: 9.137264673610632
Mahalanobis CORREGIDO (media por variable, función añadida):
0 a 1: 8.933290049992106
1 a 0: 9.137836066321533


NOTA AÑADIDA POR CODEX

Ejecución adicional — SNR = -10 dB.

Mismo modelo generador, mismas medias, misma semilla y mismo tamaño de train/test.
Solo cambia el ruido mediante la SNR. Se muestran errores, matrices de confusión, ROC y
las dos versiones de Mahalanobis. A menor SNR, observa el aumento del error y cómo la
ROC se acerca a la diagonal.



In [26] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  resultado_snr_menos10 = ejecutar_parte1(-10)


LDA | SNR=-10 dB | error TEST=0.2890 | AUC=0.785035
Matriz de confusión (filas reales, columnas predichas):
[[708 292]
 [286 714]]
QDA | SNR=-10 dB | error TEST=0.2925 | AUC=0.783575
Matriz de confusión (filas reales, columnas predichas):
[[702 298]
 [287 713]]

## Page 19

Mahalanobis ORIGINAL (media de distancias cuadradas):
0 a 1: 4.162377745490754
1 a 0: 4.3412405393580755
Mahalanobis CORREGIDO (media por variable, función añadida):
0 a 1: 4.1711287274622135
1 a 0: 4.343121093846617
