# Lab1_parte2_estudio.pdf

## Page 1

Machine Learning from Data

Lab 1: MAP and Gaussian data - Part 2

2021 - 2023 - Veronica Vilaplana - GPI @ IDEAI Research group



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

Part2: Eigenvalues of the covariance matrix and cluster
shape

In this second part we will work with the QPSK modulation. Therefore, we have a
classification problem with four classes and two features per class.

We will consider two cases: covariances of all classes identical but arbitrary (case 2 studied
in class) and different covariant matrices(case 3).

In [2] · Código original · celda 4

  import pandas as pd             #import pandas with the alias pd
  import numpy as np              #import numpy with the alias np
  import seaborn as sns           #import seaborn with the alias sns
  import scipy.stats as ss
  import matplotlib.pyplot as plt #import matplotlib.pyplot with the alias plt
  from numpy.random import default_rng
  # initialize a random seed such that every execution will raise same random sequences of
  results
  rng = default_rng(seed=5)

## Page 2

1. Data generation

Parameter initialization

The parameter σ will be derived from the desired SNR, given as input:

In [3] · Código original · celda 7

  # Input a SNR value:
  SNR = 10
  #SNR = 5

  # Design parameters
  dist=1.                # distance between classes mean
  n_classes = 4          # number of classes
  n_samples = 1000;      # number of samples per class
  n_feat = 2             # number of features per class


To switch between case 2 and case 3, comment or un-comment the following lines

In each case, you can change the value of ro

In [4] · Código original · celda 9

  ro = [0, 0, 0, 0 ]          # CASE 2
  #ro = [0.5, 0.5, 0.5, 0.5]  # CASE 2
  #ro=[0.5, 0, -0.5, 0.8]     # CASE 3



In [5] · Código original · celda 10

   # M_Means matrix containing the QPSK mean vectors
  M_Means = 0.5 * dist * np.array([[1, 1],[1, -1], [-1, 1], [-1,-1]])

  # Energy computation
  energy = 0
  for i in range(0,n_classes):
    energy = energy + np.dot(M_Means[i],M_Means[i])
  energy = energy / n_classes

  # Noise variance computation
  SNR = 10 ** (SNR/10)
  sig = energy / SNR
  #sig = sig / n_feat

  M_covar = np.zeros(shape=(4,2,2))
  sigma = sig * np.array([1,1,1,1])
  for i in range(0,n_classes):
    M_covar[i,:,:] = sigma[i] / n_feat * np.array([[1, ro[i]],[ro[i],1]])

  print(sigma)
  print(M_covar)


[0.05 0.05 0.05 0.05]
[[[0.025 0.   ]
  [0.    0.025]]

## Page 3

[[0.025 0.   ]
  [0.    0.025]]

 [[0.025 0.   ]
  [0.    0.025]]

 [[0.025 0.   ]
  [0.    0.025]]]

Dataset generation

In [6] · Código original · celda 12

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

  # shuffle data (xdata and labels, same order)
  rp = np.random.permutation(len(xdata))
  xdatas = xdata[rp]
  xlabs  = labels[rp]

  print(np.shape(xdatas))
  print(np.shape(xlabs))


(4000, 2)
(4000,)

Scatter plot

In [7] · Código original · celda 14

  # 2D scatter plot (not interactive in colab!)

  fig, ax = plt.subplots(figsize = (10,10))
  #ax = fig.add_subplot(111, projection='3d')
  col = ['tab:blue','tab:orange','tab:red','tab:green']
  for idclass in range(0, n_classes):
    idx = xlabs==idclass
    plt.scatter(xdatas[idx,0], xdatas[idx,1], color = col[idclass], label='class %d'
  %idclass,alpha=0.5);

  plt.title("simple 2D scatter plot")
  plt.legend()
  plt.show()

## Page 4

2. LDA and QDA Classifiers

We fit the models and evaluate them on the training data

In [8] · Código original · celda 16

  # Create a linear discriminant analysis classifier
  from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
  from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis
  from sklearn.metrics import accuracy_score
  from sklearn.metrics import confusion_matrix

  X_train = xdatas
  y_train = xlabs

  # Linear Discriminant Analysis

## Page 5

lda = LinearDiscriminantAnalysis(solver="svd",store_covariance=True)
  ldamodel = lda.fit(X_train, y_train)
  y_tpred_lda = ldamodel.predict(X_train)

  print('LDA model priors:',ldamodel.priors_)
  print('LDA model means:',ldamodel.means_)
  print('LDA models covariance:', ldamodel.covariance_)


  linear_error = 1. - accuracy_score(y_train,y_tpred_lda)
  print('LDA error: %f' %linear_error)
  print('LDA confusion matrix:')
  print(confusion_matrix(y_train,y_tpred_lda))


  # Quadratic Discriminant Analysis
  qda = QuadraticDiscriminantAnalysis(store_covariance=True)
  qdamodel = qda.fit(X_train, y_train)
  y_tpred_qda = qdamodel.predict(X_train)

  print('QDA model priors:',qdamodel.priors_)
  print('QDA model means:',qdamodel.means_)
  print('QDA models covariances:', qdamodel.covariance_)

  qda_error = 1. - accuracy_score(y_train,y_tpred_qda)
  print('QDA error: %f' %qda_error)
  print('QDA confusion matrix:')
  print(confusion_matrix(y_train,y_tpred_qda))


LDA model priors: [0.25 0.25 0.25 0.25]
LDA model means: [[ 0.50322188  0.50442165]
 [ 0.50836109 -0.49587292]
 [-0.50210708  0.50336684]
 [-0.49582473 -0.49706698]]
LDA models covariance: [[ 0.02558407 -0.00018018]
 [-0.00018018  0.0249871 ]]
LDA error: 0.002250
LDA confusion matrix:
[[ 999    0    1    0]
 [   0 1000    0    0]
 [   4    0  995    1]
 [   0    2    1  997]]
QDA model priors: [0.25 0.25 0.25 0.25]
QDA model means: [[ 0.50322188  0.50442165]
 [ 0.50836109 -0.49587292]
 [-0.50210708  0.50336684]
 [-0.49582473 -0.49706698]]
QDA models covariances: [array([[ 0.02458298, -0.00046806],
       [-0.00046806,  0.02352551]]), array([[ 0.02625224, -0.00013171],
       [-0.00013171,  0.02548878]]), array([[ 0.02597611, -0.00058634],
       [-0.00058634,  0.02550899]]), array([[0.02552495, 0.0004654 ],
       [0.0004654 , 0.02542513]])]
QDA error: 0.002000
QDA confusion matrix:
[[ 999    0    1    0]
 [   0 1000    0    0]
 [   3    0  996    1]
 [   0    2    1  997]]

## Page 6

Decision boundaries for the lineal model

For the lineal classifier we can plot the decision boundaries. In a multiclass problem like this,
this is a one vs. all classifier, so hyperplanes show the boundary between each class agaist
all the others.

In [9] · Código original · celda 18

  # coef_ : shape of (n_classes, n_features)
  # intercept_ :  shape of (n_classes,)

  # Plot the hyperplanes: one vs all
  fig, ax = plt.subplots(figsize = (10,10))

  col = ['tab:blue','tab:orange','tab:green','tab:red']

  for l,c, m in zip(np.unique(y_train),col,['s','x','o','+']):
      plt.scatter(X_train[y_train==l,0],
                  X_train[y_train==l,1],
                  c=c, marker=m,label='class %d' %l, alpha=0.5)
  # marker=m
  x1 = np.array([np.min(X_train[:,0], axis=0), np.max(X_train[:,0], axis=0)])

  # lines for class 0
  for i, c in enumerate(col):
      b, w1, w2 = lda.intercept_[i], lda.coef_[i][0], lda.coef_[i][1]
      y1 = -(b+x1*w1)/w2
      plt.plot(x1,y1,c=c)

  plt.title("Scatter plot with decision boundaries")
  plt.legend()
  plt.show()

## Page 7

NOTA AÑADIDA POR CODEX

Las rectas de esta figura original resuelven g_i(x)=0; en un problema multiclase la frontera
entre i y j satisface g_i(x)=g_j(x). Se conserva la figura original para poder estudiar el
notebook tal como se entregó. Los mapas de regiones que aparecen después sí
representan las clases predichas por LDA y QDA.


Plotting decision regions

We can make a different plot, where we classify all points on a 2D region around the sample
data (labels are presented with different colors) and show a scatter plot of the sample
(labels represented with different colors).

## Page 8

We make this plot for the linear and for the quadratic models.


NOTA AÑADIDA POR CODEX

Único ajuste dentro del código original, celda 20: se sustituye h = .001 por h = .02 en
la malla de visualización para evitar millones de puntos. El entrenamiento y los errores no
cambian. El resto de esta celda se conserva.



In [10] · Código original · celda 20 · AJUSTE DE MALLA SEÑALADO

  # For the lineal model

  X = X_train
  y = y_train
  h = .02 # CAMBIO AÑADIDO POR CODEX: solo resolución de dibujo; original .001


  col = ['tab:blue','tab:orange','tab:green','tab:red']
  #for idclass in range(0, n_classes):
  #  idx = xlabs==idclass
  #  plt.scatter(xdatas[idx,0], xdatas[idx,1], color = col[idclass], label='class %d'
  %idclass,alpha=0.5);


  # create a mesh to plot in
  x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
  y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
  xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                       np.arange(y_min, y_max, h))

  fig, ax = plt.subplots(figsize = (10,10))

  Z = lda.predict(np.c_[xx.ravel(), yy.ravel()])

  # Put the result into a color plot
  Z = Z.reshape(xx.shape)
  #plt.contourf(xx, yy, Z, colors = col, alpha=0.5)
  plt.contourf(xx, yy, Z, cmap=plt.cm.tab10, alpha=0.2)

  # Plot also the training points
  #plt.scatter(X[:, 0], X[:, 1], c=y, cmap=plt.cm.coolwarm)
  for idclass in range(0, n_classes):
    idx = xlabs==idclass
    plt.scatter(xdatas[idx,0], xdatas[idx,1], color = col[idclass], label='class %d'
  %idclass,alpha=0.5);


  plt.xlim(xx.min(), xx.max())
  plt.ylim(yy.min(), yy.max())
  plt.xticks(())
  plt.yticks(())
  plt.title('LDA boundaries')

  plt.show()

## Page 9

NOTA AÑADIDA POR CODEX

Único ajuste dentro del código original, celda 21: se sustituye h = .001 por h = .02 en
la malla de visualización para evitar millones de puntos. El entrenamiento y los errores no
cambian. El resto de esta celda se conserva.



In [11] · Código original · celda 21 · AJUSTE DE MALLA SEÑALADO

  # For the quadratic model

  X = X_train
  y = y_train
  h = .02 # CAMBIO AÑADIDO POR CODEX: solo resolución de dibujo; original .001

## Page 10

col = ['tab:blue','tab:orange','tab:green','tab:red']
#for idclass in range(0, n_classes):
#  idx = xlabs==idclass
#  plt.scatter(xdatas[idx,0], xdatas[idx,1], color = col[idclass], label='class %d'
%idclass,alpha=0.5);


# create a mesh to plot in
x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                     np.arange(y_min, y_max, h))

fig, ax = plt.subplots(figsize = (10,10))

Z = qda.predict(np.c_[xx.ravel(), yy.ravel()])

# Put the result into a color plot
Z = Z.reshape(xx.shape)
#plt.contourf(xx, yy, Z, colors = col, alpha=0.5)
plt.contourf(xx, yy, Z, cmap=plt.cm.tab10, alpha=0.2)

# Plot also the training points
#plt.scatter(X[:, 0], X[:, 1], c=y, cmap=plt.cm.coolwarm)
for idclass in range(0, n_classes):
  idx = xlabs==idclass
  plt.scatter(xdatas[idx,0], xdatas[idx,1], color = col[idclass], label='class %d'
%idclass,alpha=0.5);


plt.xlim(xx.min(), xx.max())
plt.ylim(yy.min(), yy.max())
plt.xticks(())
plt.yticks(())
plt.title('QDA boundaries')

plt.show()

## Page 11

[No extractable text; scanned page or image]

## Page 12

NOTA AÑADIDA POR CODEX

APÉNDICE AÑADIDO — Ejecuciones Q7 a Q12.

La ejecución original anterior corresponde a SNR = 10 dB, ro = [0,0,0,0], necesaria para
Q6. Aquí se ejecutan los otros cuatro casos del report. Se mantiene la evaluación sobre
TRAIN de la asignatura (4000 muestras). class 0 a class 3 equivalen a las clases 1 a 4 del
report.

Q8 contiene una referencia circular en el Word; siguiendo la guía, se compara Q6 con Q7.



In [12] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  # Repetición del flujo original para los casos de Q7, Q9 y Q12.
  # Las métricas siguen siendo de TRAIN, como en el notebook suministrado.
  from matplotlib.colors import ListedColormap

  def ejecutar_parte2(snr_db, correlaciones, factor_sigma0=1):
      rng_local = np.random.default_rng(5)
      shuffle = np.random.RandomState(5)
      medias = 0.5 * np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
      sigma_local = (0.5 / 10**(snr_db/10)) * np.ones(4)
      sigma_local[0] *= factor_sigma0  # Q12: aplicar ANTES de construir las matrices.
      covarianzas = np.array([
          sigma_local[k]/2 * np.array([[1, correlaciones[k]], [correlaciones[k], 1]])
          for k in range(4)
      ])
      X = np.vstack([rng_local.multivariate_normal(medias[k], covarianzas[k], 1000)
                     for k in range(4)])
      y = np.repeat(np.arange(4), 1000)
      orden = shuffle.permutation(len(X))
      X, y = X[orden], y[orden]
      modelos = [LinearDiscriminantAnalysis(solver='svd', store_covariance=True),
                 QuadraticDiscriminantAnalysis(store_covariance=True)]
      colores = ['tab:blue','tab:orange','tab:red','tab:green']
      resultado = {'snr_db': snr_db, 'X': X, 'y': y,
                   'sigma': sigma_local, 'cov': covarianzas, 'ro': correlaciones}
      print(f'SNR nominal: {snr_db} dB; ro={correlaciones}; factor sigma[0]={factor_sigma0}')
      print('sigma:', sigma_local)
      print('Covarianzas:', covarianzas)
      fig, ax = plt.subplots(figsize=(6, 5))
      for k, color in enumerate(colores):
          ax.scatter(X[y==k,0], X[y==k,1], color=color, s=8, alpha=0.4, label=f'class {k}')
      ax.set(title=f'Datos QPSK · SNR {snr_db} dB', xlabel='Feature 0', ylabel='Feature 1')
      ax.legend()
      fig.tight_layout()
      plt.show()
      gx = np.linspace(X[:,0].min()-0.5, X[:,0].max()+0.5, 300)
      gy = np.linspace(X[:,1].min()-0.5, X[:,1].max()+0.5, 300)
      xx, yy = np.meshgrid(gx, gy)
      for nombre, modelo in zip(['LDA','QDA'], modelos):
          modelo.fit(X, y)
          pred = modelo.predict(X)
          err = 1 - accuracy_score(y, pred)
          resultado[nombre.lower()+'_error'] = float(err)
          print(f'{nombre} | error TRAIN={err:.5f} ({100*err:.3f} %)')

## Page 13

print('Matriz de confusión (filas reales, columnas predichas):')
          print(confusion_matrix(y, pred))
          Z = modelo.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
          fig, ax = plt.subplots(figsize=(6, 5))
          ax.contourf(xx, yy, Z, levels=[-0.5,0.5,1.5,2.5,3.5],
                      cmap=ListedColormap(colores), alpha=0.18)
          ax.contour(xx, yy, Z, levels=[0.5,1.5,2.5], colors='black', linewidths=0.6)
          for k, color in enumerate(colores):
              ax.scatter(X[y==k,0], X[y==k,1], color=color, s=8, alpha=0.4, label=f'class {k}')
          ax.set(title=f'{nombre} · SNR {snr_db} dB · factor sigma[0]={factor_sigma0}',
                 xlabel='Feature 0', ylabel='Feature 1')
          ax.legend()
          fig.tight_layout()
          plt.show()
      return resultado



NOTA AÑADIDA POR CODEX

Q7 — Covarianza común con correlación 0,5.

Parámetros: SNR nominal = 10 dB, ro = [0.5, 0.5, 0.5, 0.5], factor aplicado a sigma[0]
= 1. Se muestran los datos, los errores de entrenamiento, las matrices de confusión y los
mapas de regiones de LDA y QDA.



In [13] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  resultado_rho05 = ejecutar_parte2(10, [0.5, 0.5, 0.5, 0.5], factor_sigma0=1)


SNR nominal: 10 dB; ro=[0.5, 0.5, 0.5, 0.5]; factor sigma[0]=1
sigma: [0.05 0.05 0.05 0.05]
Covarianzas: [[[0.025  0.0125]
  [0.0125 0.025 ]]

 [[0.025  0.0125]
  [0.0125 0.025 ]]

 [[0.025  0.0125]
  [0.0125 0.025 ]]

 [[0.025  0.0125]
  [0.0125 0.025 ]]]

## Page 14

LDA | error TRAIN=0.00000 (0.000 %)
Matriz de confusión (filas reales, columnas predichas):
[[1000    0    0    0]
 [   0 1000    0    0]
 [   0    0 1000    0]
 [   0    0    0 1000]]

## Page 15

QDA | error TRAIN=0.00000 (0.000 %)
Matriz de confusión (filas reales, columnas predichas):
[[1000    0    0    0]
 [   0 1000    0    0]
 [   0    0 1000    0]
 [   0    0    0 1000]]

## Page 16

NOTA AÑADIDA POR CODEX

Q9 y Q11 — Covarianzas distintas a 5 dB.

Parámetros: SNR nominal = 5 dB, ro = [0.5, 0, -0.5, 0.8], factor aplicado a sigma[0] =
1. Se muestran los datos, los errores de entrenamiento, las matrices de confusión y los
mapas de regiones de LDA y QDA.



In [14] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  resultado_caso3_5 = ejecutar_parte2(5, [0.5, 0, -0.5, 0.8], factor_sigma0=1)


SNR nominal: 5 dB; ro=[0.5, 0, -0.5, 0.8]; factor sigma[0]=1
sigma: [0.15811388 0.15811388 0.15811388 0.15811388]
Covarianzas: [[[ 0.07905694  0.03952847]
  [ 0.03952847  0.07905694]]

 [[ 0.07905694  0.        ]
  [ 0.          0.07905694]]

 [[ 0.07905694 -0.03952847]
  [-0.03952847  0.07905694]]

## Page 17

[[ 0.07905694  0.06324555]
  [ 0.06324555  0.07905694]]]





LDA | error TRAIN=0.06275 (6.275 %)
Matriz de confusión (filas reales, columnas predichas):
[[943  27  20  10]
 [ 35 929   2  34]
 [ 45   4 913  38]
 [ 27   4   5 964]]

## Page 18

QDA | error TRAIN=0.05900 (5.900 %)
Matriz de confusión (filas reales, columnas predichas):
[[926  29  30  15]
 [ 27 952   3  18]
 [ 32   4 927  37]
 [ 17   9  15 959]]

## Page 19

NOTA AÑADIDA POR CODEX

Q9 a Q11 — Covarianzas distintas a 10 dB.

Parámetros: SNR nominal = 10 dB, ro = [0.5, 0, -0.5, 0.8], factor aplicado a sigma[0] =
1. Se muestran los datos, los errores de entrenamiento, las matrices de confusión y los
mapas de regiones de LDA y QDA.



In [15] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  resultado_caso3_10 = ejecutar_parte2(10, [0.5, 0, -0.5, 0.8], factor_sigma0=1)


SNR nominal: 10 dB; ro=[0.5, 0, -0.5, 0.8]; factor sigma[0]=1
sigma: [0.05 0.05 0.05 0.05]
Covarianzas: [[[ 0.025   0.0125]
  [ 0.0125  0.025 ]]

 [[ 0.025   0.    ]
  [ 0.      0.025 ]]

 [[ 0.025  -0.0125]
  [-0.0125  0.025 ]]

## Page 20

[[ 0.025   0.02  ]
  [ 0.02    0.025 ]]]





LDA | error TRAIN=0.00150 (0.150 %)
Matriz de confusión (filas reales, columnas predichas):
[[1000    0    0    0]
 [   1  999    0    0]
 [   1    0  996    3]
 [   0    0    1  999]]

## Page 21

QDA | error TRAIN=0.00050 (0.050 %)
Matriz de confusión (filas reales, columnas predichas):
[[1000    0    0    0]
 [   0 1000    0    0]
 [   0    0 1000    0]
 [   0    1    1  998]]

## Page 22

NOTA AÑADIDA POR CODEX

Código nuevo solicitado expresamente en Q10.

Para SNR = 10 dB se calculan autovalores con scipy.linalg.eigvals y se comparan con
los teóricos de Q1. sigma[k] representa la varianza total σ², y cada covarianza es
(sigma[k]/2) * [[1,ro[k]],[ro[k],1]]. Las longitudes de los semiejes dependen de la
raíz cuadrada de los autovalores.



In [16] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  from scipy.linalg import eigvals
  r = resultado_caso3_10
  for k in range(4):
      cov_muestral = np.cov(r['X'][r['y']==k].T, ddof=1)
      empiricos = np.sort(eigvals(cov_muestral).real)
      teoricos = np.sort(r['sigma'][k]/2 * np.array([1-r['ro'][k], 1+r['ro'][k]]))
      print(f'Clase {k+1}: teóricos={teoricos}, empíricos={empiricos}')


Clase 1: teóricos=[0.0125 0.0375], empíricos=[0.01176798 0.03691792]
Clase 2: teóricos=[0.025 0.025], empíricos=[0.02549219 0.02630062]
Clase 3: teóricos=[0.0125 0.0375], empíricos=[0.01275742 0.03901302]
Clase 4: teóricos=[0.005 0.045], empíricos=[0.00508821 0.04599282]

## Page 23

NOTA AÑADIDA POR CODEX

Q12 — Covarianza de la clase 1 multiplicada por 30.

Parámetros: SNR nominal = 10 dB, ro = [0.5, 0, -0.5, 0.8], factor aplicado a sigma[0] =
30. Se muestran los datos, los errores de entrenamiento, las matrices de confusión y los
mapas de regiones de LDA y QDA.



In [17] · CÓDIGO AÑADIDO POR CODEX

  # CÓDIGO AÑADIDO POR CODEX
  resultado_sigma30 = ejecutar_parte2(10, [0.5, 0, -0.5, 0.8], factor_sigma0=30)


SNR nominal: 10 dB; ro=[0.5, 0, -0.5, 0.8]; factor sigma[0]=30
sigma: [1.5  0.05 0.05 0.05]
Covarianzas: [[[ 0.75    0.375 ]
  [ 0.375   0.75  ]]

 [[ 0.025   0.    ]
  [ 0.      0.025 ]]

 [[ 0.025  -0.0125]
  [-0.0125  0.025 ]]

 [[ 0.025   0.02  ]
  [ 0.02    0.025 ]]]

## Page 24

LDA | error TRAIN=0.12700 (12.700 %)
Matriz de confusión (filas reales, columnas predichas):
[[505 174 192 129]
 [  1 997   0   2]
 [  3   0 991   6]
 [  1   0   0 999]]

## Page 25

QDA | error TRAIN=0.04875 (4.875 %)
Matriz de confusión (filas reales, columnas predichas):
[[841  55  62  42]
 [ 14 986   0   0]
 [ 12   0 988   0]
 [ 10   0   0 990]]

## Page 26

NOTA AÑADIDA POR CODEX

Nota sobre Q12. sigma[0] pasa de 0,05 a 1,5 antes de construir la covarianza, por lo que
la matriz de la clase 1 es [[0.75,0.375],[0.375,0.75]]. El valor 10 dB es la SNR nominal
previa al cambio de esa clase; las otras tres covarianzas se conservan.
