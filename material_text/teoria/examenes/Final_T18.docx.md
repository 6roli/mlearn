# Final_T18.docx

|  /                 Dept. Teoria del Senyal i Comunicacions |  / Machine Learning                   / Provisional grades:                           24 January     / Visualization of the exam:              25 January / Allegations:                                        27 January / Final grades:                                      28 January /  |
| Professors:	               Josep Vidal, Verónica Vilaplana / Duration of exam:              2h 30min | Professors:	               Josep Vidal, Verónica Vilaplana / Duration of exam:              2h 30min |

Exercise 1 (1.25 points)

In a two class machine learning problem we have adopted a neural network classifier. Two structures have been tested and the two decision boundaries are displayed together with the training dataset:

Can you explain the differences in terms of the structures of the neural networks?

What would be the performance on the test dataset?

Describe a method to avoid overfitting on the design of the neural network.

Exercise 2 (1.25 points)

A feature vector xn of d components is transformed into an scalar value: .

Compute the vector w that maximizes the discriminability between classes on the y domain (MDA criterion).

What would the optimization be if w is computed using principal component analysis?

Plot two clusters associated to two classes in a 2-dimensional space d=2 for which vector w obtained in b) would provide worse discriminability than that obtained in a).

Exercise 3 (1.25 points)

Assume that the d components of vector x take binary values (0 and 1) for c = 2 classes, and the d components are statistically independent:

Prove that the discriminant function when applying MAP has the form  and identify the values of w and w0.

Assuming costs ij (i = 1,2, j = 1,2) associated to each decision, define the classification rule that minimizes the Bayesian risk.

Exercise 4 (1.25 points)

The performance of a classifier depends on the random split between training and validation databases.  Briefly describe the random forest method used to reduce this variability.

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

We want to solve a classification problem for two Gaussian classes. We compute the ROC curves considering two different SNR values (xx and yy) , for a Linear and a Quadratic classifier:

| xx dB |  |
| yy dB |  |

Analyze the curves and answer the following questions

What can you say about the covariance matrices of the two clases? Are they different? Are they scaled versions of the identity matrix? Justify your answers.

Which SNR value is higher? (xx or yy). Justify your answer.

Exercise 7 (LABORATORY) (1.25 points)

Given a labeled dataset containing N=1000 vectors with d=5 features, corresponding to c=2 classes, we want to train an SVM classifier. We split the dataset into training, validation and test subsets.

The following figures show the error surfaces for the training and validation sets, obtained with an SVM with a Gaussian kernel:

|  |  |

Explain the meaning of hyperparameters h y P.

Explain why in the error surface of the training dataset, the optimal error is obtained for very small values of h, but this does not happen in the error surface of the validation dataset. You can use in your explanation the expression of the discriminant function:

Suppose that are dealing with the SPAM/MAIL classification problem. The test set contains 50% of the total dataset. There are 450 vectors in class MAIL (‘0’) and 50 vectors in the class SPAM (‘1’). We make a prediction for one vector from the test set V_analysis. Knowing that

Compute the following probabilities:

Exercise 8 (LABORATORY) (1.25 points)

We train a neural network using back-propagation and Levenberg-Marquadt, obtaining the following error curves:

|  /  / Back-propagation |  /  / Levenberg-Marquadt |

Explain what is an ‘epoch’.

Explain the concept of ‘early stopping’.

Compare the two methods in terms of convergence speed and performance (justify the differences).

Explain why, when using Levenberg-Marquadt, we select the network weights obtained in epoch #24. What happens if we continue training the network after epoch #24?

How could you improve the performance of the network trained with backpropagation? Which hyperparameters would you change and how?
