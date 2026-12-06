# Final_T21.docx

| MLEARN | Tuesday, January 18, 2022 |
| Professors: Eduard Garcia, David Remondo, Josep Vidal, Veronica Vilaplana	                / Duration of exam:   2h 30min            / Solve the exam in these sheets, do not deliver additional ones | Professors: Eduard Garcia, David Remondo, Josep Vidal, Veronica Vilaplana	                / Duration of exam:   2h 30min            / Solve the exam in these sheets, do not deliver additional ones |

Exercise 1 (2 points)

Ensembles

a) If you have trained five different models on the exact same training data, and they all achieve 95% precision, is there any chance that you can combine these models to get better results? If so, how? If not, why?

b) What is the difference between hard and soft voting classifiers?

c) Explain similarities and differences between Random Forest Classifiers and Bagging Decision Trees?

d) Which of the following is / are true about weak learners used in boosting methods?

1. They have low variance and they don’t usually overfit

2. They have high bias, so they cannot solve hard learning problems

3. They have high variance and they don’t usually overfit

e) For binary classification, which of the following statements is / are true about AdaBoost?

1. It can be applied to neural networks

2. It uses the majority vote of learners to predict the class of a data point

3. The metalearner provides not just a classification but also an estimate of the posterior probability

Exercise 2 (1.5 points)

Bias-variance decomposition

a) To understand bias and variance, we will create a graphical visualization using a bulls-eye. Imagine that the center of the target is our true model (a model that perfectly predicts the correct values).

As we move away from the bulls-eye, our predictions get worse and worse. Imagine we can repeat our entire model building process to get a number of separate hits on the target. Each hit represents an individual realization of our model, given the chance variability in the training data we gather.

Sometimes we will get a good distribution of training data so we predict very well and we are close to the bulls-eye, while sometimes our training data might be full of outliers or non-standard values resulting in poorer predictions. Consider these four different realizations resulting from a scatter of hits on the target. Characterize the bias and variance of the estimates of the following models on the data with respect to the true model as low or high by circling the appropriate entries below each diagram.

| 1 | 2 | 3 | 4 |
|  |  |  |  |
| Bias: Low / High / Variance: Low / High | Bias: Low / High / Variance: Low / High | Bias: Low / High / Variance: Low / High | Bias: Low / High / Variance: Low / High |

b) Explain what effect will the following operations have on the bias and variance of your model. Fill in with `increases', `decreases' or `no change' in each of the cells

|   | Bias | Variance |
| Increasing k in K-nearest neighbor models |   |   |
| Pruning a Decision Tree to a certain depth |   |   |
| Removing all the non-support vectors in SVM |   |   |
| Increasing the number of hidden units in a Neural Network |   |   |
| Using dropout to train a Deep Neural Network |   |   |
| Regularizing the weights in a Neural Network |   |   |
| Increasing the number of trees in a Random Forest |  |  |

Exercise 3 (1.5 points)

Decision trees

To build a Decision Tree classifier, we have applied pre-pruning with different values of the minimum leaf size (the minimum number of training vectors associated with a leaf). In the figures below, we can see the resulting training and validation error for different values of the parameter.

Which of these trees can be expected to be the best classifier? Motivate your answer.

Now, if the confusion matrix for the best classifier is this (here columns represent ground truth and rows represent predicted values):

Would you be satisfied with the results? Comment on the quality of the obtained model in terms of the relevant performance factors that you have seen during the course. Calculate all the performance factors that you need to support your discussion.

Exercise 4  (1.5 points)

Bayesian decisions

These days, the SARS-CoV-2 disease (COVID-19) shows in Barcelona a prevalence of 2500 (14-day cumulative number of cases per 100,000 inhabitants); that is, 2.5 % of the population of Barcelona is currently infected. Before going to the campus, you take a rapid antigen test, just to be sure. Rapid antigen tests are known to have a low sensitivity/recall (near 70%) but a good specificity (close to 98%) and a good precision.

a)  With low sensitivity and high specificity, are we expecting a large number of false positives, false negatives, or both? Briefly explain the difference between those three metrics.

Assume ω1 is the class applied to an infected person, and ω2 the class for people without the disease; x{0,1}, where x=0 represents a negative test result, and x=1 a positive result. Your test was negative (yeaaaah!)

b)  According to Bayes’ theorem, what is the probability that you really don’t have the disease, that is 
P(ω2 | x=0)?

c)  If the test was positive, apply MAP criterion to decide whether you would be infected (ω1) or not (ω2); that is, P(ω1 | x=1) > P(ω2 | x=1)?

d)  If both sensitivity and specificity were 50%, what is the probability of being infected after a positive antigen test? And the probability of being infected after a negative test?

e)  Give values to πij so that the decision made by a Minimum Bayesian Risk (MBR) criterion differs from the MAP criterion in c). Assume that the cost of a correct decision is zero (i.e. π11 = π22 = 0).

Exercise 5  (1.5 points)

Support vector machines

The figures below show the training data of a two-feature problem. On the left-hand side, we can see the decision boundary obtained from the hard-margin SVM (method applicable when data are linearly separable without any feature space transformation); on the right-hand side, we find the result of a soft-margin SVM classifier, where a regularization term (the term P in the course slides) and slack variables (the variables i) are used to allow for some data to lie on the wrong side of the corresponding margin boundary.

If the number of training data samples is 100 (50 of each class), what would be the value of  the training error in the first case? And in the second case? Justify your answers.

Out of the triangle class data, and for the soft-margin case, explain how many samples would have a value of the slack variable i equal to zero. Also explain how many would have i equal to one? And how many larger than one? How do you represent the value of i on the graph for a given data sample in general?

Exercise 6 (2 points)

Neural networks

Briefly discuss the following aspects related to a multi-layer neural network (NN) used in a classification problem (give short answers):

What is the use of the cost function? Describe a cost function for a NN in a classification problem.

What is the role of the activation function? Propose two examples.

How to initialize weights when training a NN?

How learning rate affects the training of a NN in these three convergence plots (𝛳 is one parameter of the NN)?

Explain one method to avoid overfitting in NN. What are the hyperparameters that need to be considered during training for a NN that use that overfitting avoidance method?

What is the difference between Epoch, Batch, and Iteration in NN training?
