# Mlearn_lab1_guide_python.pdf

## Page 1

MACHINE LEARNING FROM DATA


                                            Lab Session 1 – MAP and Gaussian data
             Classification criteria based on maximizing posterior probability





1.      Goal ........................................................................................................................................................ 2
2.      Instructions ............................................................................................................................................. 2
3.      Introduction and previous study ............................................................................................................ 2
4.      Generation of Gaussian datasets ........................................................................................................... 2
    4.1.             Analysis of ROC curves ................................................................................................................ 2
    4.2.             Eigenvalues of the covariance matrix and cluster shape ............................................................ 3















Lab 1: MAP and Gaussian data
Machine Learning from Data                                                                                                                                                                 1

## Page 2

1.   Goal

The goal of this session is to
     •     become familiar with Python libraries NumPy, Matplotlib, Seaborn, Scikit-learn
     •     generate Gaussian datasets and estimate their parameters
     •     use MAP linear and quadratic classifiers on the generated datasets


2.   Instructions

     •     Download and uncompress the file Mlearn_Lab1.zip
     •     Answer the questions in the document Mlearn_Lab1_report.docx .



3.   Introduction and previous study

Read ScikitLearn documentation about linear and quadratic discriminant analysis https://scikit-
learn.org/stable/modules/lda_qda.html

                                                                   2
                                                               s     æ1     rö                                                            2
Q1: Compute the eigenvalues of the matrix C                  =                    as a function of the parameters r and s
                                                                     ç         ÷
                                                                 2    r      1
                                                                     è         ø


4.   Generation of Gaussian datasets



     4.1. Analysis of ROC curves

Open Colab Notebook Mlearn_lab1_1.ipynb

In this section we will use vectors of dimension d=3 (variable n_feat in the script) and c=2 classes (variable
n_classes). The three features are statistically independent, as described by their covariance matrices,
following Case 1 studied in class (see course slides, topic 2.1).

The following formula describes de model followed by the samples corresponding to each of the two
classes:

                                                                                         æ1      0    0ö
                                                                                  1    2ç               ÷
                    f(xwc)       =   N(m c,C);    c        =1,2            C   =  ds       0     1    0 ;    d     =  3
                                                                                         ç              ÷
                                                                                         ç              ÷
                                                                                           0     0    1
                                                                                         è              ø

                                ⎛average energy⎞                             ⎛           ⎞
                                                                               mTcmc
where    SNR = 10log10
                                ⎝⎜          σ2             ⎠⎟= 10log10       ⎝⎜  σ2      ⎠⎟



Read the notebook, analyse the code, identify the most relevant parts.

Run the code four times, using different SNR values. Consider the following four cases:

                                                        SNR= 3, 0, -3, -10 dB.

Observe the error probability, confusion matrices and ROC curves obtained by the following classifiers on
the test set:

Lab 1: MAP and Gaussian data
Machine Learning from Data                                                                                                                2

## Page 3

•    Linear (LC): Linear decision boundaries. By default, it assumes that class prior probabilities are the
          class relative    frequencies     (number     of elements     in the   class divided     by the   total number      of
          elements)
     •    Quadratic (QC): Quadratic decision boundaries. By default, it assumes class prior probabilities are
          class relative frequencies, and estimates different covariance matrices (one matrix per class).

Q2. Create a table including error probabilities obtained by the linear classifier (LC) and error probabilities
obtained by the quadratic classifier (QC), for each SNR value on the test set. Discuss the results.

Q3. Include in the report the confusion matrices obtained for SNR=-10db and SNR=-3dB on the test set.
Discuss the results.

Q4. Include in the report the ROC curves obtained for SNR=-10db and SNR=-3dB on the test set. Discuss
the results.

Q5. Compute the Mahalanobis distance between the two classes on the test set for SNR= 3, 0, -3,-10 dB.
Compare the results. Explain why the result differs depending on the order of the parameters.



     4.2. Eigenvalues of the covariance matrix and cluster shape

Now use Colab notebook Mlearn_lab1_2.ipynb.
In this section we will work with the QPSK modulation. Therefore, feature vectors have dimension d=2
and there are four classes or symbols (c=4).

QPSK and covariances of all classes identical but arbitrary (case 2)

Initially all the classes share the same covariance matrix, which is not diagonal (that is the case 2 explained
in class, see slides):

                                                                                    2æ1       rö
                                                                                1
                  f   xwc     =  N(m c,C);    c       =1,..,4;           C   =   s                ;    d  =  2
                    (       )                                                   d     ç          ÷
                                                                                      èr      1ø



Read the notebook Mlearn_lab1_2.ipynb, analyse the code, identify the most relevant parts.

Run the code, using SNR=10dB  for the following cases
     •    parameter r = 0
     •    parameter r = 0.5

Q6. Include the scatter plot, decision boundary, confusion matrices and error probabilities obtained using
the linear classifier (LC) and the quadratic classifier (QC) for r = 0. Compare the metrics for the two
classifiers and discuss the results.

Q7. Repeat the previous analysis (Q8) for r = 0,5. Compare the metrics for the two classifiers and discuss
the results.


Q8. Compare and discuss the results obtained in Q6 and Q7


QPSK and different covariance matrices (case 3)

Lab 1: MAP and Gaussian data
Machine Learning from Data                                                                                                     3

## Page 4

Now, each class has a different covariance matrix. This is the case 3 explained in class.

Edit the notebook Mlearn_lab1_2.ipynb to generate the QPSK modulation using SNR = +5 dB and SNR =
+10 dB, where classes (or symbols) are generated using the following parameters
     •    Symbol 1: r = +0.5
     •    Symbol 2: r = 0
     •    Symbol 3: r = -0.5
     •    Symbol 4: r = +0.8

Q9. Include the error probabilities obtained using the linear classifier (LC) and the quadratic classifier (QC)
for SNR = +5 dB and +10 dB. Compare the metrics for the two classifiers and discuss the results.

Q10. Include scatter plots for the linear and quadratic classifiers using SNR= +5 dB and SNR= +10 dB. Relate
the shape of the clusters with the eigenvalues of the covariance matrices.

For SNR = 10 dB, multiply the covariance matrix of class 1 by a large number (for example sigma(0)*=30).
Generate the data and compute the classification error, scatter plots and boundaries for the linear and
the quadratic classifiers. Observe that in this case the quadratic discriminant outperforms the linear one.

Q11. Include error probabilities, scatter plots and decision boundaries. Compare the performance of the
classifier and justify the results. Include in your answer the new value of sigma[0] and the covariance
matrix of class 1.

















Lab 1: MAP and Gaussian data
Machine Learning from Data                                                                                               4
