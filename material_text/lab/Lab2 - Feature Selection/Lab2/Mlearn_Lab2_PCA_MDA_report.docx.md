# Mlearn_Lab2_PCA_MDA_report.docx

MACHINE LEARNING FROM DATA

Report: Lab Session 2 – Feature selection – PCA and MDA

Names:

Instructions

Download and uncompress the file Mlearn_Lab2.zip

Answer the questions in the document Mlearn_Lab2_report_surnames.doc

Questions

Q1: Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR=10dB. In this case PCA is used for feature selection. Discuss the results. Analyze the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC |  |  |  |  |  |  |
| QC |  |  |  |  |  |  |

Q2: Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR=10dB. In this case MDA is used for feature selection. Discuss the results. Analyse the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC |  |  |  |  |  |  |
| QC |  |  |  |  |  |  |

Q3: Use PCA for feature selection. Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR= 0 dB. Discuss the results. Analyse the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC |  |  |  |  |  |  |
| QC |  |  |  |  |  |  |

Q4: Use MDA for feature selection. Complete the table with the training and test errors for the linear (LC) and the quadratic (QC) classifiers when using three, two and one feature, and SNR= 0 dB. Discuss the results. Analyse the scatter plots in two dimensions and in one dimension.

|  | 3 features | 3 features | 2 features | 2 features | 1 feature | 1 feature |
|  | Test | Train | Test | Train | Test | Train |
| LC |  |  |  |  |  |  |
| QC |  |  |  |  |  |  |

Q5. Include the plots of the phoneme spectra.

Q6. Include the error probabilities for the training and test sets obtained with the linear classifier (LC) and the quadratic classifier (QC), using all the features. Discuss the results.

LDA test and train error are almost the same with low error with good results

for QDA it looks like it has overfitted a little , why?

LDA train error: 0.076679

LDA train confusion matrix:

[[371 116   0   0   0]

[103 609   0   3   0]

[  0   0 512  15   3]

[  0   0   2 812   0]

[  0   0   0   0 610]]

LDA test error: 0.079823

LDA test confusion matrix:

[[157  51   0   0   0]

[ 48 259   0   0   0]

[  0   0 221   4   2]

[  0   0   1 348   0]

[  1   0   0   1 260]]

QDA train error: 0.052598

QDA train confusion matrix:

[[412  74   0   0   1]

[ 72 642   0   1   0]

[  0   0 526   3   1]

[  0   0  12 800   2]

[  0   0   0   0 610]]

QDA test error: 0.112343

QDA test confusion matrix:

[[142  65   0   0   1]

[ 67 237   1   0   2]

[  0   0 222   4   1]

[  0   0   9 338   2]

[  0   0   0   0 262]]

Q7. Include the confusion matrices for the test set obtained with the linear classifier (LC) and the quadratic classifier (QC), using all the features. Discuss the results.

The confusion matrices show the quantity of aciertos en la diagonal y cuanto fallaron fuera de ella es otra representación del error o del accuracy separado según features 5

Q8. Which features would you choose? Show the error probabilities for the training and test sets obtained with the linear and the quadratic classifier. Compare with the previous case (using all features) and discuss the results.

Using only two feautres the error for both train and tests increase significantly, compared to the previouse case.

LDA and QDA is not able to separate as efficiently the classes with onlly two features.

Looking at the matrix it looks like class1 is often confused with class 2, i would choose the features that minimize the error, howver best i can do is 10 and 25, that is where classes seem most separated in the scatter plot

Q9. Include the scatter plot and decision boundaries obtained. Discuss the results.

Q10. Show the error curves for the linear and the quadratic classifier on the training and on the test set.

Q11. Discuss which dimension is the most adequate for the linear classifier and which is the best one for the quadratic classifier. Remember that it is important not to overfit on the training data (the test error should not be much larger than the training error).

Q12. Which is the maximum number of features dmax? Show the error curves for the linear and the quadratic classifier on the training and on the test set.

Q13. Compare results and discuss the use of PCA and MDA for the Phoneme dataset using between 1 and dmax features
