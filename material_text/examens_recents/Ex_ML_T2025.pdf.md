# Ex_ML_T2025.pdf

## Page 1

Name:____________________________________________________________________                                                                                                1





                                                                                                               Friday, January 16, 2025
                                MLEARN
Professors: Eduard Garcia, David Remondo, Josep Vidal, Veronica Vilaplana
Duration of exam:   2h 30min
Solve the exam in these sheets, do not deliver additional ones

Exercise 1 (2 p) For the following statements, please mark 'T' for true and 'F' for false. Note that each
incorrect response decreases the exercise score by the same magnitude as a correct response increases
it. The final grade for this exercise will not fall below zero.

        In a multi-class KNN classifier, the predicted class is typically determined by majority voting
  1                                                                                                                                                                   T
        among the k nearest neighbors, regardless of the number of classes.

        Multi-class classification with SVMs is commonly implemented using strategies such as one-
  2                                                                                                                                                                   T
        vs-rest (also called one-vs-all) or one-vs-one.

        Increasing the regularization parameter P in a soft-margin SVM enforces a wider margin and
  3                                                                                                                                                                   F
        allows more misclassification errors.
        The KNN algorithm requires a training phase in which model parameters are optimized
  4                                                                                                                                                                   F
        using gradient descent.
        Kernelized SVMs with strong regularization may underfit multi-class datasets by
  5                                                                                                                                                                   T
        oversmoothing the decision boundaries.
        A disease diagnostic test with high sensitivity (recall) but low precision will typically
  6                                                                                                                                                                   T
        generate many false positives (FP) while producing a small number of false negatives (FN).

  7     MAP criterion can be expressed as a particular case of Minimum Bayesian Risk (MBR).                                                                           T

  8     Increasing model complexity helps improve both bias and variance.                                                                                             F

        If we can assume Gaussian features, the estimates of the parameters θi that define their
  9     distribution fx(x|ωi) do not depend on the random partition of the dataset into training and                                                                  F
        test sets.

10      Assume that, for a given application, a person’s postal code is considered a relevant feature.                                                                T
        Then, representing it as an integer number (e.g. 08034 → 8,034) is generally inappropriate.
        Standardizing numerical features (scaling them to have zero mean and unit variance) is a
11      common technique in feature engineering to ensure that all features contribute and are                                                                        F
        equally important to the model.

12      Averaging the predictions of independently trained models tends to reduce model variance.                                                                     T

13      Random forests prevent overfitting primarily by limiting the depth of the individual decision                                                                 F
        trees.
        In Neural Networks, there exists the risk that the algorithm gets stuck in local minima; an
14      approach we can use to circumvent this problem  is to use different initial values of the                                                                     T
        weights.

15      AdaBoost reduces variance by training weak learners on bootstrap samples drawn                                                                                F
        independently from the training set

16      In random forests, we restrict which features can be used for splitting in each tree node to                                                                  T
        decrease the correlation between the trees’ predictions

17      Neural Networks are highly flexible in terms of number of layers, units per layer, or initial                                                                 F
        values of weights, but the activation functions should be kept equal across different layers.
        Convolutional Neural Networks are suitable for highly dimensional problems (many
18      features), and are typically used in situations where we have very few labelled data                                                                          F
        samples.
        A good Machine Learning (ML) practitioner should focus in his/her career on mastering
19      modern ML approaches, instead of wasting time and effort to learn a wide range of ML                                                                          F
        methods, because modern ML methods are more adequate for the majority of problems.

20      The difference between Fuzzy K-means clustering and straight K-means clustering is that the                                                                   T
        former can robustify the determination of centroids in the presence of outliers.

## Page 2

Name:____________________________________________________________________                                                                                                                 2

Exercise 2 (2 p) We will address the use of KNN with imbalanced classes: class A is the minority and class
B is the majority class. Consider the following labeled training dataset in a two-dimensional feature space:

  Sample                   1                  2                  3                  4                  5                 6                  7                  8                  9

  x1                       1                  3                  2                  4                  5                 4                  5                  6                  4

  x2                       1                  1                  2                  4                  4                 5                  5                  4                  6

  Class                    A                  A                  A                  B                 B                  B                  B                  B                  B

The test sample to be classified is x=(3,3).
       a.      (0.4p) Classify the test sample according to the standard KNN with Euclidean distance for k=3
               and for k=5.
       b.      (0.4p) Modify the classification by using the so-called weighted KNN whereby each sample count
               is weighed by the inverse of the distance to the j-th sample xj: wj=1/dj. Do it also for k=3 and for
               k=5. According to these results, can you explain the potential benefits of the weighted KNN rule?
       c.      (0.4p) Explain why class imbalance may bias the decision towards the majority class even if using
               weighted KNN.
       d.      (0.4p) Propose and apply a class-balanced weighted KNN rule. Can you give an interpretation
               from a Bayesian perspective?
       e.      (0.4p) Discuss suitable and unsuitable performance metrics for evaluating KNN on imbalanced
               datasets.

Solution:
       a.      We need to compute the Euclidean distance (or its squared value) to all samples, which give the
               following values.

  Sample                   1                  2                  3                  4                  5                 6                  7                  8                  9

  d2(xj,x)                 8                  4                  2                  2                  5                 5                  8                 13                 13

  Class                    A                  A                  A                  B                 B                  B                  B                  B                  B


               For      k=3       the      closest        samples           are      3    (A),     4     (B)     and       2    (A).     The       predicted           class       is    A.
               For k=5 the closest samples are 3 (A), 4 (B), 2 (A), 5 (B) and 6 (B). The predicted class is B.

       b.      Using the modified rule, the weights are included in the computed number of neighbors per class:

  Sample                   1                  2                  3                  4                  5                 6                  7                  8                  9

  d2(xj,x)                 8                  4                  2                  2                  5                 5                  8                 13                 13

  wj=1/dj              0.354                0.5              0.707              0.707              0.447             0.447              0.354              0.277              0.277

  Class                    A                  A                  A                  B                 B                  B                  B                  B                  B


               For k=3 the closest samples are 3 (A), 4 (B) and 2 (A). The weighted count gives:
               class A: 0.707+0.5=1.207
               class B: 0.707
               The predicted class is A.

               For k=5 the closest samples are 3 (A), 4 (B), 2 (A), 5(B) and 6 (B). The weighted count gives:
               class A: 0.707+0.5=1.207
               class B: 0.707+0.447+0.447=1.601
               The predicted class is B.

## Page 3

Name:____________________________________________________________________                                                                                                                 3

               Using the weighted KNN, the decision is less influenced by the far samples. However, we still get
               different predictions: as k gets larger, more samples from class B appear because it is the most
               represented class.
       c.      Class imbalance may bias the decision because the majority class is more likely to appear among
               the k neighbours.
       d.      The proposed class-balanced weighted KNN applies a weight that is normalized by the number
               of samples on each class: wj=1/(dj Nc). The count is now:

               For k=3 the closest samples are 3 (A), 4 (B) and 2 (A). The weighted count gives:
               class A: 0.707/3+0.5/3=0.4023
               class B: 0.707/6=0.1178
               The predicted class is A.

               For k=5 the closest samples are 3 (A), 4 (B), 2 (A), 5(B) and 6 (B). The weighted count gives:
               class A: 0.707/3+0.5/3=0.4023
               class B: 0.707/6+0.447/6+0.447/6=0.2668
               The predicted class is A.

               The predicted class is now more consistent across different values of k (the same prediction is
               also  obtained for k=7). Interpretation: when dividing by the number of samples of each class we
               are actually comparing Pr(cj|x)/Pr(cj)=f(x|cj)/f(x) for different classes cj, that is, we are using the
               Neyman-Pearson criterion for classification instead of MAP.
       e.      Precision/recall, F1-score, AUC or confusion matrix are valid performance indicators. Accuracy
               should not be used.

## Page 4

Name:____________________________________________________________________                                                                                                        4
Exercise 3 (2 p) Suppose that you are using a Multilayer Neural Network. In each of the following two
undesirable situations, characterize the problem, indicate the possible causes, and propose different
strategies you would use to improve the quality of the model:
       a) (1p) You encounter a relatively large training error and a large test error.
       b) (1p) You encounter a relatively low training error and a large test error.
Solution:
       a)       In this case, we are facing a high bias situation: the model is too simple to make an acceptable
       classification of the training data and the bias is high.
        The causes for this problem could be that the amount of labelled data is too small or that the used
        network is too simple.
        If the set of labelled data is too small, we could either perform training repeatedly over many epochs,
        or we could even resort to generating synthetic data.
        If, on the other hand, we have an acceptable amount of training data, we have an underfit problem.
        We could increase the number of unit/layers to enhance the ability of the model to adhere to the
        training set.
         b)      In this case, we are facing overfitting: the model adheres to the training data very well, but the
        generalization error is large; bias is low, but variance is high.
        The causes for this problem could be either that the model is too detailed (e.g. too many units or
        weights, too many layers), or that too many training epochs have been used.
        If the model is too detailed, one approach could be to introduce regularization: we aim at minimizing
        the sum of the error function plus a function of the norm of the set of weights (multiplied by a
        regularization factor). A second approach in this case could be to use dropout, where we will select
        some weights randomly at every epoch and force them to be zero. Alternatively, we could force
        some weights to have the same values during training. Finally, we could employ ensemble methods
        to combine different neural networks; the difference between these networks could be the network
        structure, the activation functions, or the starting values of the weights.
        If the cause is not that the model is too detailed, we should suspect that too many training epochs
        have been used. In this case, we should reserve a subset of the labelled data for validation; we will
        use this validation set to estimate the error as a function of the epoch index, and stop training when
        this validation error ceases to decrease (early stopping).

## Page 5

Name:____________________________________________________________________                                                                                               5

Exercise 4 (2 p) You are investigating the sleep habits of MLEARN students, to predict whether a student
is a morning person or a night person. You gather 12 training points and their features, listed in this table,
and you decide to build a decision tree from this data.

                            Eats Breakfast              Drinks Coffee                Hours of Sleep                    Label
               1                       Yes                          Yes                              5                 Morning person
               2                       Yes                          No                               5                 Night person
               3                       Yes                          Yes                              9                 Morning person
               4                       Yes                          No                               4                 Night person
               5                       Yes                          No                               7                 Morning person

               6                       Yes                          No                               9                 Morning person

               7                        No                          Yes                              4                 Night person

               8                        No                          Yes                              5                 Night person

               9                        No                          Yes                              6                 Night person

              10                        No                          Yes                              7                 Morning person

              11                        No                          No                               6                 Night person

              12                        No                          No                               8                 Morning person


       a)(0.4 pts) a) Compute the entropy at the root node. Use log base 2 and do not use decimals.
       b)(0.4 pts) Consider a tree whose root split is 'Eats Breakfast' as shown in the figure (note that this
              tree is not optimal). Compute the information gain (or impurity gain) of this split. Simplify the
              answer as much as possible but do not use decimals.








       c)(0.6 pts) Construct a decision tree with pure leaves for the training samples. At each node choose
              the split with the highest information gain (or impurity gain). Draw your tree in the format shown
              in part (b), with a predicted label inside each leaf node and a splitting condition inside each
              internal node.
       d)(0.4 pts) Suppose we repeat the experiment but this time we gather 10.000.000 training samples
              (students) and we record their average sleeping times with one-second precision. We observe
              that the class distributions (Morning person vs Night person) strongly overlap, as in the diagram
              below (but now in a three-dimensional feature space).
              Explain why a decision tree with pure leaves is not suitable, and propose different strategies that
              we could use with a modified decision tree. Do not replace the decision tree with an alternative
              machine learning method.



        e)(0.2 pt) We decide to use an ensemble of decision trees to improve our answer to (d). Which would
              work better, a random forest or AdaBoost? Explain why.


Solution:

## Page 6

Name:____________________________________________________________________                                                                                                        6
a) There are 12 samples: 6 Morning person and 6 Night person.


b) The left child and the right child have six training samples each; both children have four of
one class and two of the other class. Therefore, the entropy for either child is



The weighted average for the two children is the same. The entropy gain is



c)






d) If the class distributions strongly overlap, then forcing pure leaves means the tree will keep
splitting to adapt to tiny fluctuations and essentially memorise individual samples (especially
with very fine-grained continuous features like seconds). That yields extremely deep trees, tiny
leaves, overfitting / high variance and poor generalisation.
What to do instead with a modified decision tree:
       ●       Stop splitting before purity (early stopping), e.g. changing values for tree parameters:
               setting lower values for max depth, higher values for minimum samples per leaf, or
               minimum information gain to split.
       ●       Prune after training
       ●       Allow impure leaves and predict the majority class (or class probabilities) in each leaf
               rather than using 100% purity.
e) In the overlapping/noisy setting of (d) a random forest reduces variance by averaging many
high-variance trees (bagging + feature randomness). It tends to be robust when individual trees
would overfit. AdaBoost focuses progressively on “hard” or misclassified points. In strongly
overlapping distributions, this can cause the model to focus excessively in noise and outliers,
leading to overfitting.

## Page 7

Name:____________________________________________________________________                                                                                                                 7
Exercise 5 (2 p) During wine production, three ambient conditions are monitored, which influence
product quality: fermentation temperature (X), cellar relative humidity (Y), and oxygen exposure level (Z).
A sample of wine batches is later analyzed to determine whether each batch meets quality requirements
or exhibits defects. The goal is to design a machine-learning classifier that predicts whether a batch is
prone to be defective (class 0) or not (class 1) based on the features X, Y, and Z. After some pre-processing,
the scatter plot of the three features looks as follows:









If covariance matrices are:

Answer the following questions and briefly justify your answers:
       a)      Which matrix corresponds to class 0 (defective) and which one to class 1 (good)?
       b)      If you had to reduce the system to two metrics, which two would you choose, and why? If you
       were forced to keep only one feature, which would it be?
       c)      To test the “Gaussianity” of the input features, we use the Shapiro-Wilk test at a 95% confidence
       level. Complete the following table, indicating whether the null hypothesis of “Gaussianity” for the
       feature X is accepted or rejected:
                            Feature X                           p-value                Acceptance/Rejection of H0
                            Class 0                             0.087
                            Class 1                             0.043
               Which other methods would you use to test “Gaussianity” of data?
       d) Assuming that features are all Gaussian, do you think a quadratic discriminant will significantly
       outperform a linear discriminant?
       e) Assume now that both classes are equally probable. Let X, Y and Z be Gaussian and uncorrelated
       features,          and      assume          that     covariance            matrix        A    =   B.       Mean        vectors         for    the     two       classes       are:
       µ0     =   (0.4,     -0.25,       0.5)     and      µ1    =   (-0.4,      0,   0.4).      The      last    batch       comes         with      a    sensor        reading         of
       x = (0, 0, 0). Would you drink a toast with it or not, Mr Bayes?

## Page 8

Name:____________________________________________________________________                                                                                                                 8
 Solution
       a)      Features in Class 0 show a larger variance, which corresponds to the diagonal elements of the
       covariance matrix. Therefore, C0 = A, and C1 = B. Also, class 1’s features X and Z are negatively
       correlated, which is reflected only in B.
       b)      Combination of X and Y seems to provide the best separability.  The single feature with the best
       separability is X (less overlap in X distributions for class 0 and 1)
       c)      Confidence at 95% → significance α = 0.05 (Reject if p-value < α)
  Feature X                      p-value                    Acceptance/Rejection of H0
  Class 0                        0.087                       Accept
  Class 1                        0.043                       Reject
 For other methods to assess Gaussianity, check Lab0!
       d)      When         the     classes        have different              covariance            matrices,         the     optimal         decision         boundaries            are
       quadratic surfaces. Consequently, a linear discriminant is suboptimal and will generally perform
       worse than a quadratic discriminant.
       e) With those assumptions, the MAP classifier reduces to computing the Euclidean distance between
       the unlabeled sample and each class mean, and assigning the sample to the class with the smallest
       distance. D(x, Class0) = 0.69; D(x, Class1) = 0.57 and x is classified as Class 1 (drink responsibly!)
