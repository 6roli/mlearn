# ML_Lab6_NN.pdf

## Page 1

Lab 6

Neural networks

## Page 2

Objectives

• Learn how to train a Neural Network
• Use a Neural Network to solve the MNIST classification problem

## Page 3

Lab 6
•
   Toy examples: classify using a perceptron and a MLP



•
   MNIST: handwritten digits, 28x28 graylevel images (inverse scale);
•  60000 train set, 10000 test set (we will use subsets of 15000 and 2500 samples, resp.)

## Page 4

Neural Networks


                                                                                    {'activation': 'relu’,

                                                                                    'alpha': 0.0001,

                                                                                    'batch_size': 'auto’,
•
    MultiLayerPerceptron model: class MLPClassifier
                                                                                    'beta_1': 0.9,

                                                                                    'beta_2': 0.999,

                                                                                    'early_stopping': False,
from sklearn.linear_model import MLPClassifier
                                                                                    'epsilon': 1e-08,
mlp = MLPClassifier(hiden_layer_sizes=(10),solver='sgd’,
                                                                                    'hidden_layer_sizes': 10,
learning_rate_init=0.01, max_iter=500)
                                                                                    'learning_rate': 'constant',
mlp.fit(X, y)
                                                                                    'learning_rate_init': 0.01,
mlp.get_params()
                                                                                    'max_fun': 15000,

                                                                                    'max_iter': 500,

                                                                                    'momentum': 0.9,
•   Predict class labels:
                                                                                    'n_iter_no_change': 10,

 mlp.predict(Xt)                                                                    'nesterovs_momentum': True,

                                                                                    'power_t': 0.5,

                                                                                    'random_state': 1,
•   Predict probability estimates:
                                                                                    'shuffle': True,
mlp.predict_proba(Xt)
                                                                                    'solver': 'sgd’,

                                                                                    'tol': 0.0001,

                                                                                    'validation_fraction': 0.1,

                                                                                    'verbose': False,

                                                                                    'warm_start': False}

## Page 5

Main parameters

•   Hidden layer sizes: number of neurons at each layer
      •
           Ex1: one hidden layer 100 neurons: (100) (default)
      •
           Ex2: three hidden layers, 30 neurons each: (30,30,30)

•   Activation function: relu (default), identity, logistic, tanh

•   Solver: sgd, adam (default)

•   Learning rate init: initial learning rate

•   Learing rate: schedule for updating learning rate, constant (default), invscaling, adaptive

•   Momentum

•   Nesterov_momentum

•   Alpha: L2 penalty (regularization)

•   Batch size: ‘auto’ (default: min(200, num samples))

## Page 6

Learned weights / loss

Attributes:
mlp.coefs_ list of shape (n_layers - 1,), weight matrices
mlp.intercepts_ list of shape (n_layers - 1,), bias vectors
mlp.best_lost_ mínimum loss reached
mlp.loss_curve_ list of shape (n_iter,) loss at each iteration

plt.plot(mlp.loss_curve_)

## Page 7

Hyperparameter search

Example:

from sklearn.model_selection import GridSearchCV
grid_search = sklearn.model_selection.GridSearchCV(estimator= model,
param_grid={"clf__hidden_layer_sizes": hidden_layer_sizes,
            "clf__activation": activation,
            "clf__learning_rate_init": learning_rate_init},
cv=sklearn.model_selection.ShuffleSplit(n_splits=1, train_size=0.75,
random_state=1)
)

grid_search.fit(X_train,y_train)

grid_search.cv_results_ results of each iteration, can be imported as a DataFrame
grid_search.best_params_ best set of parameters

grid_search.predict(X_train)
grid_search.predict(X_test)

## Page 8

Multi-class metrics

Classification report:






Precision / recall per class: one vs all view

                                                                                           "
Macro average: computes the metric for each class individually and averages them !             𝑚𝑒𝑡𝑟𝑖𝑐_𝑐𝑙𝑎𝑠𝑠#
                                                                                        " ∑#$!
                            !
                                       "
Weighted average:                          𝑠𝑢𝑝𝑝𝑜𝑟𝑡_𝑐𝑙𝑎𝑠𝑠# × 𝑚𝑒𝑡𝑟𝑖𝑐_𝑐𝑙𝑎𝑠𝑠#
                      %&'()_+,--&.' ∑#$!
                      !                                  !      #$             #-
Balanced accuracy:
                      " 𝑠𝑒𝑛𝑠𝑖𝑡𝑖𝑣𝑖𝑡𝑦   + 𝑠𝑝𝑒𝑐𝑖𝑓𝑖𝑐𝑖𝑡𝑦   =  "  %&' ')*%+,' +.,/ ')*%+,'


                      If multi-class, balanced accuracy = macro average of recall

## Page 9

Multi-class metrics

Micro-average: aggregate contributions from all classes before calculating the metric

                          ∑0&..10' -.13#0'#&4+
Micro averge accuracy:
                            '&'() -.13#0'#&4+

                                     ∑./!
Micro average precisión (𝑃5#0):
                                  ∑(./!12/!)

                                 ∑./!
Micro average recall (𝑅5#0):
                              ∑(./!124!)

Micro average F1: 5/"!#6"!#
                   /"!#16"!#

     from sklearn.metrics import precision_score, recall_score, f1_score

     precision_micro = precision_score(y_true, y_pred, average='micro')
     recall_micro = recall_score(y_true, y_pred, average='micro')
     f1_micro = f1_score(y_true, y_pred, average='micro')

## Page 10

Multi-class metrics

Micro vs macro metrics

Micro-average:
•    Gives equal weight to each instance, so it favours large classes in imbalanced datasets (the majority class dominates).
•    More appropriate when overall performance across all samples is the goal.
•    Can hide poor performance on minority classes.

Macro-average:
•    Gives equal weight to each class, regardless of how many samples it has.
•    More appropriate when balanced performance across classes is important, especially in imbalanced datasets.
•    Can drop significantly if the model struggles with rare classes.
