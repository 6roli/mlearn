# ML_Lab4_Slides_T2025.pdf

## Page 1

Lab 4

Cross validation

## Page 2

Lab4
• Objectives
     – Cross-validation: evaluating estimator performance
           • Train_test_split
           • Shuffle-Split / Stratified Shuffle-Split
           • kFold / Stratified kFold
     – Hyperparameter search and model search



                  Machine Learning
                                                                                                            2

## Page 3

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
                                                                                                                                  3
...

## Page 4

Hyperparameter tuning: train-val-test set


                                                                       •     Data is split into 3 subsets
Make%sure%examples are%in%random order
                                                                       •     The sets must be disjoint
Split data D in%3: Dtrain%Dvalid%Dtest

                                                                               –    Training and Validation set used only to find
               (x 1 ,y1 )
                                                                                    the right predictor (optimize
D=
                                                                                    hyperparameters)
               (x 2 ,y2 )

                                                   Training'                           •   Repeat training on 𝐷𝑡𝑟𝑎𝑖𝑛        and evaluation

                                                                                           on 𝐷𝑣𝑎𝑙𝑖𝑑  for each value of
                                                   set'Dtrain
                                                                                           hyperparameter

                                                                                       •   Select the best performing value of
                                                                                           hyperp. *

                                                                                       •   Retrain the model using training +
                                                   Validation                              validation data using  the best
                                                                                           hyperparameter
                                                   set'Dtest

                                                                               –    A Test set used to report the performance of
                                                                                    the algorithm
                                                   Test set'

               (x N , yN )                         Dtest
                                                                       •     Extension: do N different splits of the train-val
                                                                             subsets, repeat training on train and average N
                                                                             val results for each hyperparameter

                         Machine Learning
                                                                                                                                           4
...

## Page 5

Hyperparemeter tuning with k-fold cross validation
•   For small datasets (but enough data to keep an independent test set)
•   Divide training data into k equal sized folds: train on k-1 folds,and validate on the remainder fold
•   Perform k iterations (changing the validation fold).
•   Compute average performance across the k iterations





          How many folds?
          •   Practical rule of thumb: 5-fold or 10-fold cross validation
          •   LOOCV: leave-one-out cross-validation, K=N (when the dataset is very small)
                  Machine Learning
                                                                                                       5

## Page 6

Hyperparameter search in scikit-learn

A search consists of:
•   an estimator (regressor or classifier such as kNNClassifier)
•   a parameter space
•   a method for searching or sampling candidates
•   a cross-validation scheme
•   a score function.


GridSearchCV: exhaustively considers all parameter combinations
A GridSeachCV object internally iterates over a parameter grid and computes cross-
validated scores for each hyper-parameter set.


RandomizedSearchCV: can sample a given number of candidates from a parameter
space with a specified distribution. Implements a randomized search over parameters,
where each setting is sampled from a distribution over possible parameter values.
efficiency.

                Machine Learning
                                                                                                     6

## Page 7

GridSearchCV

Main parameters:
•    estimator: the model
•    param_grid: list of parameters and list of values for each one
•    cv: Cross validation procedure (none (default 5-fold CV), int (k in k-fold CV),
     ShuffleSplit, etc)

Example:
from sklearn.model_selection import GridSearchCV

hidden_layer_sizes = [(100,), (100, 100)]
activation = ["logistic", "relu"]
learning_rate_init = [0.001, 0.01]

grid_search = sklearn.model_selection.GridSearchCV(estimator= model,
param_grid={"clf__hidden_layer_sizes": hidden_layer_sizes,
            "clf__activation": activation,
            "clf__learning_rate_init": learning_rate_init},
cv=sklearn.model_selection.ShuffleSplit(n_splits=1, train_size=0.75, random_state=1)
)

grid_search.fit(X_train,y_train)

grid_search.cv_results_           results of each iteration, can be imported as a DataFrame
grid_search.best_params_ best set of parameters

grid_search.predict(X_train)
grid_search.predict(X_test)

                  Machine Learning
                                                                                                                     7

## Page 8

Lab4

Hyperparameter search:
•   Dataset: with data from breast biopsies, for the purpose of diagnosing breast
    cancer. For each patient, the data set contains 9 different attributes; we will use
    only 3

•   Use knn and try to find the best k
      1.  using the whole training data to train and select k
      2.  splitting training-validation set (first manual split, then using train_test_split)
      3.  repetitions of random splits and averaging (first manually and then using
          shuffle-split iterator)
      4.  Kfold cross validation (first manually and then using  Kfold iterator)



                   Machine Learning
                                                                                                           8

## Page 9

Lab4
Model selection:
•   Dataset: pima, prevalence of diabetes in women of Pima Indian heritage,
    living near Phoenix, Arizona, USA. 7 features.
•   Compare LDA, QDA and kNN
•   Train and evaluate the model:
      •  using the whole training data to train and evaluate
      •  Using Kfold cross validation using  Kfold iterator



               Machine Learning
                                                                                                    9
