# ML_Lab1.pdf

## Page 1

Lab1

MAP and Gaussian Datasets

## Page 2

Discriminants for Gaussian classes

                                      x                w                                                                                                                 i• MAP decision rule wMAP = arg max Pr (                                                           )                       wi
•  Density function for class i :   f x ( x wi ) ! N ( μ i , Ci )

•  A priori probability:   Pr (wi )

•  Discriminant function for MAP    hi ( x ) = ln f x ( x wi ) + ln Pr (wi ) =

                                                              1                              = -            T    -1              d              1                                                                                      ln C i + ln Pr (wi )                                                              2 (                                      x - μ i ) C i   ( x - μ i ) - 2                                                                          ln ( 2p) - 2

                                            Ci = σ2I
•  Three cases for the covariance matrix:   Ci = C
                                            Ci = arbitrary



                      Machine Learning                                                                                 2

## Page 3

Synthetic Gaussian datasets

•  Case 1:              f (x | wc) = N(µc,σ2I)

example with c=2 classes, d=3 features (Mlearn_lab1_1.ipynb)
                                                                                                            in Lab1 code: Variables
                                                                   M_means and M_covar
•  Case 2:             f (x | wc) = N(µc,C)

example with c=4 classes, d=2 features (Mlearn_lab1_2.ipynb)


Apply MAP for cases 1 or 2:


•  discriminant is a linear function
•  decision boundaries are hyperplanes (lines for d=2, planes for d=3)
•  decision boundary:                          wtx + w0 = 0
                              w1x1 + w2x2 +...+ wdxd + w0 = 0


               Machine Learning                                                                                 3

## Page 4

Synthetic Gaussian datasets



                                                                                                    in Lab1 code: Variables•  Case 3:                  f (x | wc) = N(µc,Cc)                                                              M_means and M_covar
example with c=4 classes, d=2 features (Mlearn_lab1_2.ipynb)



Apply MAP for case 3:


•  discriminant is a quadratic function
•  decision boundaries are hyper-quadratic (lines, spheres, ellipsoids,
   paraboloids, hyperboloids...)
•  decision boundary:
                             wt Ax + wtx + w0 = 0


example d=2    x12A11 + x22A22 + x1A12x2 + x2A21x1 + w1x1 + w2x2 + w0 = 0



                  Machine Learning                                                                                 4

## Page 5

Synthetic Gaussian datasets

In the Notebooks:

•  Case1: c=2 classes, d=3 features (Mlearn_lab1_1.ipynb)

       f          = N (m c , C);   c = 1,2                 æ 1  0  0 ö        (      x wc )                                                                        1   2 ç         ÷                              ⎛ average energy ⎞           ⎛ mcTmc ⎞                          C = d s  0  1  0  ;  d = 3   SNR = 10log10              2          10log10        2                                                           ç         ÷                                                            ⎝⎜   σ       ⎠⎟=                 ⎝⎜ σ      ⎠⎟                                                           ç         ÷                                                           è 0  0  1 ø

    Run the code several times, using different SNR values (SNR = 3, 0, -3, -10)

•  Case2: c=4 classes, d=2 features (Mlearn_lab1_2.ipynb)

                                                                         2 æ 1 rö        f          = N (m c , C);   c = 1,..,4                 1        (      x wc )                         C = d s ç       ÷ ;  d = 2                       r  1                                                        è       ø
•  Case3: c=4 classes, d=2 features (Mlearn_lab1_2.ipynb)

       f (x | wc) = N(µc,Cc)               𝐶𝑐  Each class c a different cov matrix Cc (different r)


                      Machine Learning                                                                                 5

## Page 6

Scikit-learn

•   https://scikit-learn.org/stable/ open source ML library in Python


•  Data representation:
    –  feature matrix [n_samples, n_features]  (NumPy array o Pandas DataFrame)
    –  target array [n_samples] (NumPy array o Pandas Series)


•   Scikit-learn Estimator API provides a consistent interface for a wide range of ML applications
•   Typically, the steps for using the Scikit-Learn estimator API are the following:
          1. Choose a class of model by importing the appropriate estimator class from Scikit-Learn
           2. Choose model hyperparameters by instantiating this class with desired values.
           3. Arrange data into a features matrix and target vector.
           4. Fit the model to the data by calling the fit() method of the model instance
           5. Apply the Model to new data:
             - For supervised learning, often we predict labels for unknown data using the predict() method.
             - For unsupervised learning, we often transform or infer properties of the data using the
       transform() or predict() method.



                      Machine Learning                                                                                 6

## Page 7

Linear and quadratic discriminant analysis in scikit-learn

Obtaining linear and quadratic classifiers using scikit-learn:


•   Classifier design using the training dataset: features in matrix X_train, labels in vector y_train

          # Linear Discriminant Analysis
          lda = LinearDiscriminantAnalysis(solver="svd",store_covariance=True)
          ldamodel = lda.fit(X_train, y_train)

          # Quadratic Discriminant Analysis
          qda = QuadraticDiscriminantAnalysis(store_covariance=True)
          qdamodel = qda.fit(X_train, y_train)


•  Predicted labels for data in matrix X_test, labels in y_test

          y_tpred_lda = ldamodel.predict(X_test)
          y_tpred_qda = qdamodel.predict(X_test)




                      Machine Learning                                                                                 7

## Page 8

Metrics

•  Confusion matrix: provides a by-class comparison between the results of the predicted and the actual
   classes.
    –  Correct classifications are in the diagonal



                                                        Predicted class                                      Predicted class

                                                   class1   class2   class3                            class1   class2   class3

                                          class1   x(1,1)    x(1,2)    x(1,3)                    class1  5       3       0
                                Actual                                               Actual
                                          class2   x(2,1)    x(2,2)    x(2,3)                    class2  2       3       1
                                 class                                                 class
                                          class3   x(3,1)    x(3,2)    x(3,3)                    class3  0       2       11



•  Accuracy: measures the proportion of correct classifications (no distinction between classes)
                                      ∑!"#$  𝑥(𝑖, 𝑖)
                   𝐴=
                                    ∑!"#$  ∑%"#$   𝑥(𝑖, 𝑗)
•  Error rate: 1 - accuracy
                  𝐸= 1 −𝐴




                      Machine Learning                                                                                 8

## Page 9

Metrics for binary problems

•  Binary classification problem: 2 classes. The class of interest is commonly called the positive class,
   and the other negative class.

                                                                              Predicted class

                                                                                 positive          negative

                                                                 True positive     False negative
                                                              positive
                                                       TP           FN
                                          Actual class
                                                                   False positive    True negative
                                                        negative
                                                       FP           TN

               𝑇𝑃+ 𝑇𝑁     𝑇𝑃+ 𝑇𝑁
•  Accuracy:  𝐴=      =                       Error rate:  𝐸= 1 −𝐴
                               𝑎𝑙𝑙    𝑇𝑃+ 𝐹𝑃+ 𝑇𝑁+ 𝐹𝑁

                                                             𝑇𝑃         𝑇𝑃•  Recall (sensitivity, true positive rate):                                  𝑅= 𝑇𝑃𝑅=                                                                       𝑎𝑐𝑡𝑢𝑎𝑙 𝑝𝑜𝑠𝑖𝑡𝑖𝑣𝑒𝑠= 𝑇𝑃+ 𝐹𝑁
                                                        𝑇𝑃          𝑇𝑃
•  Precision                          𝑃=                                                               𝑝𝑟𝑒𝑑𝑖𝑐𝑡𝑒𝑑 𝑝𝑜𝑠𝑖𝑡𝑖𝑣𝑒= 𝑇𝑃+ 𝐹𝑃

                                                         𝐹𝑃         𝐹𝑃
•  False positive rate:                      𝐹𝑃𝑅=                                                                   𝑎𝑐𝑡𝑢𝑎𝑙 𝑛𝑒𝑔𝑎𝑡𝑖𝑣𝑒= 𝑇𝑁+ 𝐹𝑃



                      Machine Learning                                                                                 9

## Page 10

Metrics for binary problems

•  Receiver Operating Characteristics or ROC curve is a plot of the true positive rate (TPR) against the
    false positive rate (FPR), obtained varying the classifier threshold.


•  One classifier produces a single point in ROC space; plotting the point for each possible threshold
    results in a curve





                                                                                                                                                               Figures: Wikipedia ROC


                      Machine Learning                                                                                10

## Page 11

Metrics

•  Mahalanobis distance: squared Mahalanobis distance between an observation x and a sample
    distribution with mean μ2 and covariance matrix C2:
                     DM (x,ω2) = (x −µ2)T C2−1(x −µ2)

    squared Mahalanobis distance between two classes:

                      DM (ω1,ω2) =    (x −µ2)T C2−1(x −µ2)                                                                                x∈ω1∑
    where the mean and covariance matrix are estimated using the training dataset. Note that this is not a
    symmetric measure





                      Machine Learning                                                                                      11

## Page 12

Metrics in scikit-learn

Metrics module: from sklearn.metrics import

•  Error and confusion matrix:

             linear_error = 1. - accuracy_score(y_test,y_test_lda)
             confusion_matrix(y_test,y_test_lda)


 Note: ConfusionMatrixDisplay can be used to visually represent a confusion matrix



•  Receiver Operating Characteristic (ROC)

      ldaroc = RocCurveDisplay.from_estimator(ldamodel,X_test,y_test, ax=ax[0])


•  Mahalanobis distance:
    – See def mahalanobis(x=None, data=None, cov=None)




                  Machine Learning                                                                                12
