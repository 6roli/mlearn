# Final_T19.docx

|  /                 Dept. Teoria del Senyal i Comunicacions |  / Machine Learning                   / Provisional grades:                           20 January     / Visualization of the exam:              21 January / Allegations:                                        22 January / Final grades:                                      24 January /  |
| Professors:	               Josep Vidal, Verónica Vilaplana / Duration of exam:              2h 30min | Professors:	               Josep Vidal, Verónica Vilaplana / Duration of exam:              2h 30min |

Exercise 1 (1.25 points)

In a two class machine learning problem we have adopted a neural network classifier. Two structures have been tested and the two decision boundaries are displayed together with the training dataset:

Can you explain the differences in terms of the structure of the neural networks?

What do you think will be the performance on the test dataset?

Describe a method to avoid overfitting on the design of the neural network.

Explain the concept of underfitting and what would be a decision boundary in such case.

Exercise 2 (1.25 points)

A feature vector xn of d components is transformed into an scalar value using a vector w: that is obtained using a certain criterion. The number of available vectors is N.

What is the vector w that maximizes the discriminability between classes on the y domain (MDA criterion).

What would the criterion be if w were computed using principal component analysis (PCA)?

Plot an example of two clusters associated to two classes in a 2-dimensional space (d=2) for which vector w obtained in b) would provide worse discriminability than that obtained in a).

Exercise 3 (1.25 points)

Assume that the d components of vector x take binary values (0 and 1) for c = 2 equally probable classes, and that the d components are statistically independent:

Prove that the discriminant function when applying MAP has the form  and identify the values of w and w0.

Assuming costs ij (i = 1,2, j = 1,2) associated to each decision, define the classification rule that minimizes the Bayesian risk.

Exercise 4 (1.25 points)

a) Briefly describe the bagging method.

b) Explain why it is used in combination with a weak classifier.

Exercise 5 (LABORATORY) (1.25 points)

We want to train/validate a classification system using K-nearest neighbors. We will use a cross-validation procedure to find the optimal value of K. The pseudo-code is the following:

cp = cvpartition(length(Labels_train),’kfold’,K_folds);

For 1,…,K_folds

logic_vector_train = training(cp,k0);

logic_vector_valid = test(cp,k0);

X_train_red = X_train(logic_vector_train==1,:);

Labels_train_red = Labels_train(logic_vector_train==1);

X_valid = X_train(logic_vector_valid==1,:);

Labels_valid = Labels_train(logic_vector_valid==1);

For

……….

………..

End

End

……….

……….

Write the missing parts of the Matlab code to choose the optimal value of K. You can use the following functions:

knn_classifier = fitcknn(BD_train,Etiq_train,’NumNeighbors’,num_neigh);

this function creates a NN classifier from the training dataset BD_train, using num_neigh neighbors

knn_out = predict(knn_classifier,BD_topredict);

this function applies the knn_classifier classifier to predict the class of the vectors contained in BD_topredict

Exercise 6 (LABORATORY) (1.25 points)

We want to solve a classification problem for vectors x of 2 components (d=2) that can be modeled as two Gaussian classes. The following formula describes de model followed by the samples corresponding to each of the two classes:

where

a) Find the eigenvalues of C as a function of  and .

The two classes are generated using the parameters:     . We train a linear classifier and compute the ROC curves considering two different SNR values:

SNR1						SNR2

b) Which SNR is higher, SNR1 or SNR2? Justify your answer.

c) Sketch the scatter plot and decision boundaries for the two cases.

Exercise 7 (LABORATORY) (1.25 points)

Let us consider the training data  where  and . A soft-margin SVM solves

s.t.

a) 	Is a soft-margin SVM more likely to overfit if P is large or small?

b) 	Explain one way of choosing P in practice.

c) 	What does it mean for a feature j if the j-the component in vector w is close to 0?

d)	Give an interpretation of the two terms of Equation (1):  and

e)	Given a labeled dataset containing N=1000 vectors with d=5 features, corresponding to c=2 classes, we want to train an SVM classifier. We split the dataset into training, validation and test subsets. Suppose that we are dealing with the SPAM/MAIL classification problem. The test set contains 50% of the total dataset. There are 450 vectors in class MAIL (‘0’) and 50 vectors in the class SPAM (‘1’). We make a prediction for one vector from the test set V_analysis.  Knowing that:

we are interested in determining the reliability of the decisions adopted by this SVM on a vector V. Can you compute the following probabilities and interpret the result?

Exercise 8 (LABORATORY) (1.25 points)

We train a neural network using back-propagation and Levenberg-Marquardt, obtaining the following error curves:

|  /  / Back-propagation |  /  / Levenberg-Marquardt |

Explain what is an ‘epoch’.

Explain the concept of ‘early stopping’.

Compare the two methods in terms of convergence speed and performance (justify the differences).

Explain why, when using Levenberg-Marquardt, we select the network weights obtained in epoch #24. What happens if we continue training the network after epoch #24?

How could you improve the performance of the network trained with backpropagation? Which hyperparameters would you change and how would you select them?
