# T5_ClassifierCombination_ejercicios.pdf

## Page 1

Exercises MLEARN


Chapter 5. Evaluation and combination of
                                                       classifiers












                                                                                                                         February 2026

## Page 2

Exercise 1

You are given a dataset with 1000 samples and 100 features (x1, x2, …, x100), where only
10 features are actually relevant to predicting a binary target y ∈ {0,1}. You decide to use
ensemble learning methods to improve the model’s accuracy and robustness.

Feature selection

     1)    Briefly describe at least two approaches you could use for feature selection before
           training your model.
     2)    Supposing you apply Recursive Feature Elimination (RFE) using a Random
           Forest classifier, describe how RFE works with Random Forests. Why might
           Random Forests be a good choice for feature ranking?

Bagging and Random Forests

     3)    Explain the difference between Bagging and Random Forests.
     4)    If you train a Random Forest, how does introducing randomness in feature
           selection at each split improve performance compared to pure Bagging?
     5)    Suppose you grow each tree fully (without pruning) and average their predictions.
           Explain why Random Forests are less prone to overfitting than a single decision
           tree, even though each individual tree may overfit.

Boosting and Feature Importance

     6)    Now consider training a AdaBoost classifier on the same dataset. Describe briefly
           how boosting differs from bagging.
     7)    In boosting, why is it important to                            regularize (e.g., limit tree depth or add
           shrinkage)?
     8)    How can you use the                     feature importance scores                    from      a   decision tree-based
           AdaBoost model to select a reduced feature set?

Suppose you train both a Random Forest and a AdaBoost model and obtain the following
accuracy results on validation data:

                             Model          Top 20 Features Used All 100 Features Used
                       Random Forest                    89%                           88%
                          AdaBoost                      91%                           89%

     9)    Based on these results, what conclusions can you draw about the effect of feature
           selection on model performance?
     10) Which model would you recommend for deployment, and why?
     11) Suppose you want to combine Random Forest and AdaBoost into an ensemble
           (e.g., through stacking). Describe how stacking would work and how you would
           set up the training process.





                                                                                                                                           2

## Page 3

Exercise 2
Consider the following training dataset for a binary classification problem:

                                                      Sample x1 x2 y
                                                           A        1   2 0
                                                           B        2   1 0
                                                           C        3   3 1
                                                           D        4   3 1
                                                           E        3   1 0
                                                           F        4   4 1

Let us train a shallow decision tree using Gini impurity and a maximum depth = 1.
     1.    Compute the Gini impurity of the root node.
     2.    Evaluate candidate splits.
     3.    Select the best split.
     4.    Draw the resulting stump.
Let us now assume we train 3 decision trees using bagging with bootstrap sampling and
random feature selection (a random forest).
     5.    Explain the role of bootstrap aggregation.
     6.    Explain why trees become decorrelated.
     7.    Predict the class of a new sample: x = (3.5, 2.5)
     8.    Given the outputs of the 3 trees:
                   •     Tree 1 → class 1
                   •     Tree 2 → class 1
                   •     Tree 3 → class 0
           compute the final Random Forest prediction.
     9.    Why does AdaBoost mainly reduce bias?
     10. Which method is more sensitive to overfitting, AdaBoost or Random Forest?








                                                                                                                                           3

## Page 4

Solutions

Exercise 1

1) Approaches for feature selection:
     −    Filter Methods: Use statistical tests to select features independently of the model,
          e.g., mutual information, ANOVA F-test, or correlation thresholds.
     −    Use     a predictive       model      to   evaluate      feature     subsets,     e.g.,   Recursive       Feature
          Elimination (RFE).
     −    Embedded          Methods:        Perform       selection      during      model      training,     e.g.,    Lasso
          regression or tree-based models using feature importance in the computation of
          impurities.

2) RFE with Random Forests:
     −    RFE iteratively removes the least important features based on model importance
          scores.
     −    At each step:
                1.   Fit a model (e.g., Random Forest).
                2.   Rank features by importance, include the impurity reduction.
                3.   Eliminate the least important feature(s).
                4.   Go back to 1 until desired number of features remains.

    Why Random Forests for RFE? Random Forests can naturally rank features via metrics
    like impurity importance or permutation importance. Additionally, they handle high-
    dimensional data well and are robust to irrelevant features.

 3) Difference between Bagging and Random Forests:
     −    Bagging: Averages predictions of multiple base learners trained on different
          bootstrap samples of the training set.
     −    Random Forests: Extends bagging by also randomly selecting a subset of features
          at each split to reduce correlation between trees.

4) Benefits of feature randomness in Random Forests:
     −    Reduces the chance that all trees use the same dominant features.
     −    Encourages         diversity     in   the   ensemble,       which      lowers     variance      by    combining
          outputs and improves generalization.
     −    Prevents over-reliance on strong features (or predictors) that may dominate early
          splits.

5) Why Random Forests are less prone to overfitting:
     −    While      individual       trees    may     overfit    (especially       deep     ones),    their    errors     are
          uncorrelated due to randomness.
     −    Averaging their outputs reduces variance significantly. As a result, the ensemble
          generalizes better than a single overfit tree.

6) Boosting vs. Bagging:
     −    Boosting: Models are trained sequentially; each new model focuses on correcting
          the shortcomings of the model above in the stack.
     −    Bagging: Models are trained in parallel on different subsets of the data.

7) Using feature importance from AdaBoost is based on several importance measures:

                                                                                                                             4

## Page 5

−     Gain: How much a feature improves accuracy when used in splits.
     −     Frequency: How often the feature is used in splits.
     −     Cover: Number of samples affected by splits on the feature.

    Using those measures, we can reduce the feature set by

     −     Selecting top-k features based on these metrics.
     −     Retraining the model on the reduced feature set to assess impact on performance.

9) Observations from the table:

                                           Model           Top 20 Features All 100 Features
                                     Random Forest                89%                    88%
                                         AdaBoost                 91%                    89%

    Feature       selection        improved         performance            in   both     models,        confirming          that    many
    features are irrelevant/noisy and that reducing dimensionality improves generalization.

10) AdaBoost with top 20 features:

                 −     Highest accuracy.
                 −     More efficient (fewer features = faster inference).
                 −     Likely to generalize better due to regularization and smaller feature set.

11) Stacking setup:
     −     Base models: Random Forest and AdaBoost.
     −     Outer meta-model (blender): A simple classifier (e.g., logistic regression).
      −    Training process:
            o     Split training data into k-folds.
            o     Train base models on k-1 folds and predict on the held-out fold.
            o     Collect predictions as new features for the meta-model.
            o     Train meta-model on these predictions.
            o     At test time: base models make predictions → passed to meta-model →
                  final prediction.

       Advantages of stacking:
            o     Combines strengths of multiple models.
            o     Learns to trust the better-performing base model in different regions of the
                  input space.







                                                                                                                                           5

## Page 6

Exercise 2

1.   The classes are equally represented and therefore p0 = p1 = 0.5 and the Gini impurity
     in the root node is 0.5.
2.   We test splits on x1. The three possible thresholds are:

       Split 1: x1<1.5

       Left node: Sample A. class 0. Impurity: iL=0

       Right node: Samples: B, C, D, E, F. classes: 0,1,1,0,1. p0=2/5, p1=3/5. Impurity: iR=0.48

       Weighted impurity: isplit=0·1/6+0.48·5/6=0.4

       Split 2: x1<2.5

       Left node: Samples A,B. class 0. Impurity: iL=0

       Right node: Samples: C,D,E,F. classes: 1,1,0,1. p0=1/4, p1=3/4. Impurity: iR=0.375

       Weighted impurity: isplit=0·2/6+0.375·4/6=0.25

       Split 3: x1<3.5

       Left node: Samples A,B,C,E. class 0,0,1,0. p0=3/4, p1=1/4. Impurity: iL=0.375

       Right node: Samples: D,F. class: 1. Impurity: iR=0

       Weighted impurity: isplit=0.375·4/6+0·2/6=0.25

3.   According to the impurity values splits 2 and 3 are valid.
4.   Decision rule:
                if x1 < 2.5 → predict class 0
                otherwise → predict class 1
     except sample E, which becomes misclassified.
5.   Bootstrap aggregation (bagging) trains each tree on a different random sample of the
     data, reducing correlation among trees, and decreasing variance. Each tree sees a
     slightly different dataset.
6.   At each split only a subset of features is considered. This prevents all trees from:
7.   choosing    the   same    dominant     feature, becoming       identical.   Thus,   the   ensemble
     becomes more diverse.
8.   Majority vote: class 1 → 2 votes, class 0 → 1 vote, and the predicted class is 1.
9.   Because    boosting    sequentially    corrects   previous    errors,   gradually   improves     the
     model fit, and increases model expressiveness.
10. AdaBoost because trees are trained sequentially.


                                                                                                        6
