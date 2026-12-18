# ML_Lab2_Slides_T2025_PCA_MDA.pdf

## Page 1

Lab 2

Classification with MAP criterion
PCA vs MDA feature selection

Synthetic & PHONEME dataset

## Page 2

Lab2
Objectives:
•   Dimensionality reduction (feature selection) using PCA and MDA
•   Application to a real dataset
•   Split the dataset into training and test subsets


Feature selection  is the process of selecting a subset of relevant features for
use in model construction.


Feature selection techniques help to
     – Simplify the classifier model
     – Reduce the computational cost / training times
     – Avoid the curse of dimensionality
     – Improve generalization by reducing overfitting

             Machine Learning
                                                                                                 2

## Page 3

Feature selection techniques


                 See
Machine Learning  https://scikit-learn.org/stable/modules/feature_selection.html3

## Page 4

Dimensionality reduction through a linear transform

Goal: Reduce the number of features :


Possible solutions for W:
     1.
           Projection of vectors xk on subspace that minimizes the reconstruction
           error (MSE): principal component analysis (PCA)

     2.
           Projection of vectors xk on the subspace that maximizes the separation
           between classes: multiple discriminant analysis (MDA)

Take into account
     The reduction matrix W must be created using the training dataset


               Machine Learning
                                                                                                   4

## Page 5

Scatter matrix


                                          %           𝐱                                                                 average of samples from class i
             𝐦! = 1
                                𝑁!
                                         𝐱∈$!
                                                                                                    )

                      𝐦        = 1                     %                    𝐱     = 1                                                       average of all samples
                                                                                                            𝑁!𝐦!
                                       𝑁                                                  𝑁%
                                              𝐱∈      $",...,$#                                  !'(

                                                  %                     𝐱     −      𝐦             𝐱    −       𝐦         *                  Total              data dispersion
                      𝐒* =
                                        𝐱∈       $",...,$#


                      c                                                                                                c
                                                                                                   T                                                                                                      T
S          =                                 x-m                          x-m                                +                                m           -m                  m           -m
    T                                    (                      i  )(                         i  )                                         (          i                 )(            i                 )
                  åå                                                                                               åå
                    i=1      xÎD                                                                                     i=1       xÎD
                                      i                                                                                                 i
                  !""""#""""$!"""""#"""""$
                                                          S                                                                                                   S
                                                               C                                                                                                   B


                 Sum of intra-class                                                                                                                      Inter-class scatter matrix
                    scatter matrices

                    Machine Learning
                                                                                                                                                                                                                                                  5

## Page 6

PCA (Principal Component Analysis)

Objective:
                                           +$
                                          %
                                                𝑤!*𝑆*𝑤!
•     Maximize:
                                          !'(

•     Constraints:
                                          𝑤!*𝑤! = 𝐸

Solution:

•     Columns of W:  d’  eigenvectors associated with the largest eigenvalues of  ST

                                                                   S w            =lw
                                                                      T       i           i     i

Property:
•     The eigenvectors  point in the direction of maximum dispersion

Problem:

•     PCA minimizes the approximation squared error but it does not guarantee the
      separability of the classes


                       Machine Learning
                                                                                                                                                            6

## Page 7

PCA (Principal Component Analysis)
PCA does not guarantee a good separation of classes


                 Machine Learning                                                                    7

## Page 8

MDA (Multiple Discriminant Analysis)

Objective:

•      Maximize inter-class separability while minimizing the intra-class scatter
•      We measure the separability and scatter using the ellipsoid volumes, assuming
       data Gaussianity
•      This is supervised! We need labels

Formulation:
                                                                                  T
                                                                             W S W
                                                                                        B
•      Maximization:                         W      =    arg max
                                                                                  T
                                                                    W
                                                                             W S W
                                                                                        C

Solution:

•      d’ ≤ min(d,c-1)  (c: number of classes)
•      W columns: generalized eigenvectors associated to the largest eigenvalues:
                                                                                                              -1
                                   S w             =sS w                                Þ                 S S w                  =sw
                                       B       j            j    C        j                                   C       B       j            j      j

•      If we need more dan min(d,c-1) features we can define groups of features in x
       and compute MDA on each group.


                                Machine Learning
                                                                                                                                                                               8

## Page 9

MDA (Multiple Discriminant Analysis)

Machine Learning                                                                     9

## Page 10

PCA in scikit-learn

n_components = number of components to keep.

               pca = PCA(n_components=2)
               pca.fit(X_train)
               X_train_pca1 = pca.transform(X_train)
               X_test_pca1 = pca.transform(X_test)

If n_components is not set all components are kept
               pca = PCA()
               pca.fit(X_train)
               X_train_pca = pca.transform(X_train)
               X_test_pca = pca.transform(X_test)


              Machine Learning                                                                   10

## Page 11

MDA in scikit-learn

   Linear Discriminant Analysis (LDA ->MDA)

   A classifier with a linear decision boundary, generated by fitting class conditional densities to the
   data and using Bayes’ rule. The model fits a Gaussian density to each class, assuming that all
   classes share the same covariance matrix.

              lda = LinearDiscriminantAnalysis(solver="svd",store_covariance=True)
              ldamodel = lda.fit(X_train, y_train)
              y_tpred_lda = ldamodel.predict(X_train)
              y_testpred_lda = ldamodel.predict(X_test)


   The fitted model can also be used to reduce the dimensionality of the input by projecting it to
   the most discriminative directions, using the transform method.

mda = LinearDiscriminantAnalysis(n_components=2)                 mda = LinearDiscriminantAnalysis()
mda.fit(X_train, y_train)                                        mda.fit(X_train, y_train)
X_train_mda2 = mda.transform(X_train)                            X_train_mda =
X_test_mda2 = mda.transform(X_test)                              mda.transform(X_train)
                                                                 X_test_mda = mda.transform(X_test)

                     Machine Learning                                                                  11

## Page 12

Phoneme dataset


•    A dataset was formed by selecting five phonemes for classification based on digitized
     speech from TIMIT database (speech recognition)

•    Vectors correspond to 5 possible phonemes or classes:
     ‘aa’ (695) ‘ao’(1022) ‘dcl’(757) ‘iy’(1163) ‘sh’(872).
                                                                                  !
•    Each vector has been obtained computing 𝑙𝑜𝑔                    𝑇𝐹    𝑥𝑛         where the sequence 𝑥           𝑛
     corresponds to part of a recording of a phoneme at a sampling rate of 16 kHz.
•    For each vector we initially have 256 features, corresponding to the spectrum between
     0 and 8 kHz
•    In Lab2 we will work just with the first 64 samples (frequencies 0 to 2 kHz).


                                                          https://web.stanford.edu/~hastie/ElemStatLearn/data.html
                  Machine Learning
                                                                                                                   12

## Page 13

Example: one vector per class

                                                                            256
                                                                            features
                                          d = 64
                                          features



Machine Learning
                                                                                  13

## Page 14

All samples per class – Avg per class

  Machine Learning                                                                  14

## Page 15

Data / Classifier design
Dataset split
•   Training set     X_train y_train (70%)
•   Test set           X_test, y_test (30%)

Design of a linear (LC) and a quadratic (QC) classifier
•   Dataset with d=256 (or 64) features
•   Reduced dataset using manual selection of 2 features
•   Reduced dataset (dimension d’) using PCA


              Machine Learning
                                                                                                             15

## Page 16

Lab2

Part1 (Mlearn_lab2_1_IntroPCA.ipynb)
•   Understand the use of PCA for dimensionality reduction (toy example, digits image dataset),
    tSNE example

Part2 (Mlearn_lab2_2_Synthetic_PCA_MDA.ipynb)
•   Use synthetic Gaussian datasets (c=3 classes, d=3 features) for different SNR values
•   Train Lc and Qc classifiers using all the features
•   Train Lc and Qc classifiers after dimensionality reduction using PCA and MDA

Part3 (Mlearn_lab2_3_Phoneme.ipynb)
•   Use Phoneme dataset (c=5 classes, d=256 features)
•   Train Lc and Qc classifiers using the first d=64 features
•   Train Lc and Qc classifiers using d’=2 manually selected features

Part2 (your code) Mlearn_lab2_4_Phoneme_PCA_MDA.ipynb
•   Use Phoneme dataset
•   Train Lc and Qc classifiers using d’ features selected with PCA / MDA
•   Show Lc and Qc training/test error curves for varying number of features selected with PCA
    / MDA


                   Machine Learning
                                                                                                     16

## Page 17

Lab2
•   PCA: training/test errors for LC and QC as a function of the dimension


                 Machine Learning                                                                   17

## Page 18

Lab2
•   MDA: training/test errors for LC and QC as a function of the dimension

min(d, c-1)

In blocks of
4 features

                  Machine Learning                                                                       18
