# ML_Lab3_Slides_T2025.pdf

## Page 1

Lab 3

K-NN

## Page 2

Introduction
• Objectives

     – Use a non-parametric classifier, k-nearest neighbors.
     – Test this method on an image dataset of handwritten digits
     – Use a simple grid search cross-validation for hyperparameter
         selection
     – Learn how to use scikit-learn pipelines



                 Machine Learning
                                                                                                        2

## Page 3

ZIP dataset
•   Each vector of d=256 features represents an image of size 16x16 (read by
    raws) from one of ten classes corresponding to handwritten digits 0 to 9.
•   Parameters
     –   total number of vectors in the Training dataset: 7291
     –   total number of vectors in the Test dataset: 2007
     –   initial dimension of the vectors d=256
     –   number of classes c=10




                   Machine Learning
                                                                                                          3

## Page 4

k-nearest neighbors

For each test vector find the ”k” closest training vectors and predict the most
popular class among the K training vectors (majority voting)

Example: ZIP dataset. There are 10 classes (digits 0 to 9). Vectors to classify
are images of handwritten digits


                                                 KNN
                                                                             ωˆ = 0,1,...,9
   x ∈!256×1                                                                      {          }



   x ∈!256×1                        PCA / MDA                    KNN
                                                                                       ωˆ = 0,1,...,9
                                                                                             {          }
                                                       !!  !

              Machine Learning
                                                                                                           4

## Page 5

Example: dimensionality reduction from 256 to 64 features using PCA
                                                            Sample
                                                            original
                                                            images
                                                                                                    Eigenimages



                                                              Sample
                                                              reconstructed
                                                              images

Can we still recognize digits using the reconstructed images?

                    Machine Learning
                                                                                                                                          5

## Page 6

Example: scatter plot using PCA (9 features)


                   Machine Learning
                                                                                                          6

## Page 7

Example: scatter plot using MDA (9 features)


                   Machine Learning
                                                                                                          7

## Page 8

kNN in scikit-learn

•    class sklearn.neighbors.KNeighborsClassifier(n_neighbors=5, *, weigh
     ts='uniform', algorithm='auto', leaf_size=30, p=2, metric='minkowski
     ', metric_params=None, n_jobs=None)

•    n_neighbors int, default=5 Number of neighbors to use

•    Weights: Weight function used in prediction. Possible values:
             ‘uniform’: uniform weights. All points in each neighborhood are weighted equally.
             ‘distance’ : weight points by the inverse of their distance.
             [callable] : a user-defined function

•    Algorithm: Algorithm used to compute the nearest neighbors (N samples, D features):
             ‘brute’ will use a brute-force search (for small N)
             ‘kd_tree’ will use KDTree (for large N and small D, retrieval in O(log(N))
             ‘ball_tree’ will use BallTree (for large N and large D)
             ‘auto’ decides the most appropriate algorithm based on the values passed to fit

•    Metric: Metric to use for distance computation. Default is “minkowski”


                     Machine Learning
                                                                                                                        8

## Page 9

Pipelines in scikit-learn
•   Scikit-learn provides a Pipeline utility to help automate machine learning workflows.

•   A Pipeline can be used to chain multiple estimators into one. This is useful as there is
    often a fixed sequence of steps in processing the data, for example feature selection,
    normalization and classification.

•   Purposes
     –   Convenience and encapsulation You only have to call fit and predict once on your
         data to fit a whole sequence of estimators.
     –   Joint parameter selection You can grid search over parameters of all estimators in
         the pipeline at once.
     –   Safety Pipelines help avoid leaking statistics from your test data into the trained
         model in cross-validation, by ensuring that the same samples are used to train the
         transformers and predictors.

•   All estimators in a pipeline, except the last one, must be transformers (i.e. must have a
    transform method). The last estimator may be any type (transformer, classifier, etc.).


                  Machine Learning
                                                                                                      9

## Page 10

Pipelines in scikit-learn

We wil define a pipeline that
1. Standardizes features by removing the mean
2. Reduces dimensionality and
3. Applies a kNN classifier

model = Pipeline([
('center', StandardScaler(with_mean=True, with_std=False)),
('reduce_dim', PCA(n_components=10)),
('clf', KNeighborsClassifier())
])

Fit all the transformers one after the other, and fit the classifier:

model.fit(X_train, y_train)

Apply all the transforms and finaly calls the predict of the last estimator:

pred_train = model.predict(X_train)
pred_test = model.predict(X_test)

                     Machine Learning
                                                                                                                        10

## Page 11

Simple train-test procedure


                                                                            If there are no hyperparameters!!
           (x 1 ,y1 )
D=
           (x 2 ,y2 )
                                                                         •    Provided large enough dataset D drown
                                                                              from pdata
                                                Training'set'
                                                                         •    Arrange samples in random order
                                                Dtrain

                                                                         •
                                                                              Split dataset in two: Dtrain and Dtest

                                                                         •
                                                                              Use Dtrain to find the best predictor f

                                                                         •
                                                                              Use Dtest to evaluate the generalization
                                                                              performance of f

            (x N   , yN    )                    Test set'Dtest



                       Machine Learning
                                                                                                                                  11
...

## Page 12

Hyperparameter tuning: train-val-test set

Make%sure%examples are%in%random order

Split data D in%3: Dtrain%Dvalid%Dtest                                    •     Data is split into 3 subsets

               (x 1 ,y1 )                                                         –   Training and Validation set used only
D=
                                                                                      to find the right predictor (optimize
               (x 2 ,y2 )                                                             hyperparameters)

                                                   Training'
                                                                                         •   Repeat training on 𝐷𝑡𝑟𝑎𝑖𝑛        and
                                                   set'Dtrain
                                                                                             evaluation on 𝐷𝑣𝑎𝑙𝑖𝑑      for each
                                                                                             value of hyperparameter

                                                                                         •   Select the best performing value
                                                                                             of hyperp.

                                                                                         •   Retrain the model using training
                                                   Validation
                                                                                             + validation data using  the best
                                                   set'Dtest
                                                                                             hyperparameter

                                                                                  –   A Test set used to report the
                                                                                      performance of the algorithm
                                                   Test set'
               (x N , yN )                         Dtest
                                                                          •     The sets must be disjoint


                         Machine Learning
                                                                                                                                           12
...

## Page 13

Parameter search: GridSearchCV
•   GridSearchCV exhaustively considers all parameter combinations

•   The GridSearchCV instance implements the usual estimator API: when “fitting” it
    on a dataset, all the possible combinations of parameter values are evaluated
    and the best combination is retained. A GridSeachCV object internally iterates
    over a parameter grid and computes cross-validated scores for each hyper-
    parameter set.

•   Main parameters: estimator (KNN), param_grid (n_neighbors and possible
    values), cross validation strategy (here just one split)

•   Score function: by default, it uses the score function of the estimator:
    accuracy_score for classification



                 Machine Learning
                                                                                                      13

## Page 14

Parameter search: GridSearchCV

model2 = Pipeline([
('center', StandardScaler(with_mean=True, with_std=False)),
('reduce_dim', dim_reducer),
('clf', KNeighborsClassifier())])

Ks = [1, 2, 3, 4, 5, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15]

grid_search_cv = GridSearchCV(estimator = model2,
param_grid={"clf__n_neighbors": Ks},
cv=StratifiedShuffleSplit(n_splits=1,
train_size=0.75,random_state=1), return_train_score=True)
grid_search_cv.fit(X_train, y_train)
pred_train = grid_search_cv.predict(X_train)
pred_test = grid_search_cv.predict(X_test)


            Machine Learning
                                                                                                 14

## Page 15

Feature scaling

•   Feature scaling is a method used to standardize the range of
    independent variables or features of data.

•   Why it is important?
     – If range of inputs varies, in some algorithms, object functions will not work
         properly.
     – Gradient descent converges much faster with feature scaling done. Gradient
         descent is a common optimization algorithm used in logistic regression,
         SVMs, neural networks etc.
     – Algorithms that involve distance calculation like KNN, Clustering are also
         affected by the magnitude of the feature.

     Note: Tree-based algorithms are almost the only algorithms that are not
     affected by the magnitude of the input


                 Machine Learning
                                                                                                      15

## Page 16

Feature scaling
How to perform feature scaling? sklearn.preprocessing package

StandardScaler

MinMaxScaler
MaxAbsScaler

RobustScaler

               Machine Learning
                                                                                                    16
