# ML_Lab5_SVM_slides.pdf

## Page 1

Lab 5

Support Vector Machines

## Page 2

Introduction
•   Objectives
     – SPAM dataset: a binary classification problem
     – Linear and non-linear Support Vector Machine classifiers
     – Hyperparameter selection
     – Performance metrics



                Machine Learning                                                                    2

## Page 3

SVM

Linear SVM classifier:


Separable classes: An SVM classifier seeks the hyperplane

that best separates samples from the two classes


Function to minimize:

                                     N
                             2
            L = 1              −
                    2 w            ∑αi yi wT                xi + w0
                                              (     (                    )−1)
                                    i=1


We obtain a convex problem depending on αi. It can be
solved using standard optimization software

                                                                                          ⎧
                 N             N    N                                                             αi ≥    0
                                                                                          ⎪
                                                                                                N
         L =             −  1
                    αi      2          αiαk    yiykxTi   xk          subject to           ⎨
                ∑             ∑∑
                i=1            i=1k=1                                                                      = 0
                                                                                          ⎪   ∑αi      yi
                                                                                               i=1
                                                                                          ⎩

Classification of a vector x


                                                                             NSV
                                                                           ⎛                          ⎞
                                                                                          T
           yˆ = sign g ( x)                                                  ∑αi      yixi  x + w0
                        (         ) = sign (wTx + w0) = sign
                                                                           ⎝⎜i=1                      ⎠⎟



                                   Machine Learning                                                                                                                                           3

## Page 4

SVM
Linear SVM classifier:

Non-separable classes: no hyperplane can separate the
classes without error. We permit some training vectors wrongly
classified

            yi (wTxi + wo) ≥1−ξi      i = 1,...,N

and introduce a penalization for non-null values of ξi:



Using the Lagrangian:
                    N          N                                             N
            2
L = 1         + P          −
     2 w               ξi                                    (        )         βiξi
                   ∑         ∑αi yi (      wT  xi + w0   )−    1−ξi         ∑
                                     (                                 )−
                    i=1       i=1                                           i=1

The penalization parameter P must be validated

                        Machine Learning                                                                                            4

## Page 5

SVM


       Non-linear SVM classifier:


       Uses kernel functions

                                                                                        ⎧
       N             N    N                                                                  0 ≤  αi ≤    P
                                                                                        ⎪
                                                                                             N
L =            −  1
          αi      2          αiαk    yiyk   K (xi   ,xk  )         subject to           ⎨
      ∑             ∑∑
      i=1            i=1k=1                                                                     αi   yi= 0
                                                                                        ⎪   ∑
                                                                                             i=1
                                                                                        ⎩


       Example: a Gaussian Kernel

                                                                       2
             K xi,xk
                 (            ) = exp −          σ12 xi −        xk
                                            (                             )
                                                                            σ2 is a parameter that
       Classification of a vector x:                                        must be validated

                                 NSV
                              ⎛                                             ⎞
             yˆ = sign
                                       αi   yi  K (xi      ,x)    + w0
                                 ∑
                              ⎝⎜  i=1                                       ⎠⎟



                                   Machine Learning                                                                                                                                                 5

## Page 6

SPAM dataset
Each vector in the dataset corresponds to a received email
Dataset:
•   Classes: c=2 (spam, mail)
•   Samples: N = 4601 (1813 spam and 2788 mail)
•   Features: d=57 frequency of a particular word in the email. The last features
    correspond to run-length attributes that measure the length of sequences of
    consecutive capital letters.
Goal: build a spam filter



                Machine Learning                                                                        6

## Page 7

Content of a feature vector

                                       !"#$%&' (%F*"&%'                                                             !"#$%&' (%F*"&%'
                                             !"        #$%&'(%)*'+,-)."""""""""/$01203$345"                             67"         #$%&'(%)*'8,94."""""""""/$01203$345"
                                             :"        #$%&'(%)*',&&%)44.""""""/$01203$345"                             6!"         #$%&'(%)*'1)80)1."""""""/$01203$345"
                                             6"        #$%&'(%)*',88.""""""""""/$01203$345"                             6:"         #$%&'(%)*';<=.""""""""""/$01203$345"
                                             ["        #$%&'(%)*'6&."""""""""""/$01203$345"                             66"         #$%&'(%)*'&,1,."""""""""/$01203$345"
                                             <"        #$%&'(%)*'$3%.""""""""""/$01203$345"                             6["         #$%&'(%)*'[!<.""""""""""/$01203$345"
                                             ?"        #$%&'(%)*'$@)%."""""""""/$01203$345"                             6<"         #$%&'(%)*';<."""""""""""/$01203$345"
                                             ="        #$%&'(%)*'%)+$@)."""""""/$01203$345"                             6?"         #$%&'(%)*'1)/A0$8$_C."""/$01203$345
                                             ;"        #$%&'(%)*'201)%0)1."""""/$01203$345"                             6="         #$%&'(%)*'!aaa."""""""""/$01203$345"
                                             a"        #$%&'(%)*'$%&)%.""""""""/$01203$345"                             6;"         #$%&'(%)*'b,%14.""""""""/$01203$345"
                                            !7"        #$%&'(%)*'+,28."""""""""/$01203$345"                             6a"         #$%&'(%)*'b+."""""""""""/$01203$345"
                                            !!"        #$%&'(%)*'%)/)2@).""""""/$01203$345"                             [7"         #$%&'(%)*'&2%)/1."""""""/$01203$345"
                                            !:"        #$%&'(%)*'#288."""""""""/$01203$345"                             [!"         #$%&'(%)*'/4."""""""""""/$01203$345"
                                            !6"        #$%&'(%)*'b)$b8)."""""""/$01203$345"                             [:"         #$%&'(%)*'+))120_.""""""/$01203$345"
                                            !["        #$%&'(%)*'%)b$%1."""""""/$01203$345"                             [6"         #$%&'(%)*'$%2_20,8."""""/$01203$345"
                                            !<"        #$%&'(%)*',&&%)44)4.""""/$01203$345"                             [["         #$%&'(%)*'b%$c)/1.""""""/$01203$345"
                                            !?"        #$%&'(%)*'(%))."""""""""/$01203$345"                             [<"         #$%&'(%)*'%)."""""""""""/$01203$345"
                                            !="        #$%&'(%)*'93420)44."""""/$01203$345"                             [?"         #$%&'(%)*')&3.""""""""""/$01203$345"
                                            !;"        #$%&'(%)*')+,28.""""""""/$01203$345"                             [="         #$%&'(%)*'1,98).""""""""/$01203$345"
                                            !a"        #$%&'(%)*'C$3.""""""""""/$01203$345"                             [;"         #$%&'(%)*'/$0()%)0/)."""/$01203$34
                                            :7"        #$%&'(%)*'/%)&21."""""""/$01203$345"                             [a"         /A,%'(%)*'d.""""""""""""/$01203$345"
                                            :!"        #$%&'(%)*'C$3%."""""""""/$01203$345"                             <7"         /A,%'(%)*'e.""""""""""""/$01203$345"
                                            ::"        #$%&'(%)*'($01."""""""""/$01203$345"                             <!"         /A,%'(%)*'f.""""""""""""/$01203$345"
                                            :6"        #$%&'(%)*'777.""""""""""/$01203$345"                             <:"         /A,%'(%)*'g.""""""""""""/$01203$345"
                                            :["        #$%&'(%)*'+$0)C.""""""""/$01203$345"                             <6"         /A,%'(%)*'h.""""""""""""/$01203$345"
                                            :<"        #$%&'(%)*'Ab."""""""""""/$01203$345"                             <["         /A,%'(%)*'i.""""""""""""/$01203$345"
                                            :?"        #$%&'(%)*'Ab8.""""""""""/$01203$345"                             <<"         /,b21,8'%30'8)0_1A',@)%,_)."/$01203
                                            :="        #$%&'(%)*'_)$%_)."""""""/$01203$345"                             <?"         /,b21,8'%30'8)0_1A'8$0_)41."/$01203$
                                            :;"        #$%&'(%)*'?<7.""""""""""/$01203$345"                             <="         /,b21,8'%30'8)0_1A'1$1,8."""/$01203$3
                                            :a"        #$%&'(%)*'8,9.""""""""""/$01203$345"                      ""                 ""


7
                                   Machine Learning

## Page 8

Validation of parameters

Dataset split into 2 subsets (stratified splitting)

•   Train: X_train, y_train,      80%
•   Test: X_test, y_test,         20%

Parameter validation (brute force: grid search):
•   Split Train set into training (75%) and validation (25%) subsets
•   Train linear SVM
     –   Find best hyperparameter P
•    Train non-linear SVM
     –   Find best hyperparameters (P, σ2)
     –   compute f1 score on validation set
•   Compute metrics on the train / test set

               Machine Learning                                                                        8

## Page 9

Performance metrics


   Precision, Recall (=Sensitivity), Specificity:


                                      Actual class
                               positive            negative
                            True positive       False positive
                                                                         Precision
              positive            TP                  FP
                                                Type I error
Predicted
  class
                           False negative       True negative
              negative            FN                  TN                                      TP
                            Type II error                                            P =
                                                                                          TP + FP = #corr#eccltalysscifliaesds iafiseSdPaAs MSPAM
                                                                                                        TP
                                                                                     R = Sens =
                      Recall / Sensitivity /       Specificity /
                                                                                                    TP + FN = #correc#tltyo tcallaossfifSiPedAaMs SPAM
                      True Positive Rate           True negative rate
                                                                                               TN
                                                                                     Sp =
                                                                                            TN + FP = #correc#tltyo tcallaossfiMfieAd IaLs MAIL



   F score: A measure that combines precision and recall is the harmonic mean

   of precision and recall, the traditional F-measure or balanced F-score:


                                                                  Fscore = 2 P      ×   R
                                                                                P + R

                          Machine Learning                                                                                                          9

## Page 10

SVM in ScikitLearn

class sklearn.svm.SVC(*, C=1.0, kernel='rbf', degree=3, gamma='scale',
coef0=0.0, shrinking=True, probability=False, tol=0.001, cache_size=2
00, class_weight=None, verbose=False, max_iter=1, decision_function_sh
ape='ovr', break_ties=False, random_state=None)


C : Regularization parameter. The strength of the regularization is inversely proportional to C (C=P)

                                                                                                        𝟏
kernel{‘linear’, ‘poly’, ‘rbf’, ‘sigmoid’, ‘precomputed’}        specifies the type of kernel 𝜸    =
                                                                                                      𝟐𝝈𝟐
Be careful sklearn rbf parameter gamma
https://scikit-learn.org/stable/auto_examples/svm/plot_rbf_parameters.html

from sklearn import svm
clf = svm.SVC()
clf.fit(X_train, y_train)
clf.predict(X_test)


                  Machine Learning                                                                                     10

## Page 11

SVM in ScikitLearn

Notes:
•     The multiclass support is handled according to a one-vs-one scheme.                                           In
      total, n_classes * (n_classes - 1) / 2 classifiers are constructed and each one trains
      data from two classes.

•     The implementation is based on libsvm. The fit time scales at least quadratically with the number
      of samples and may be impractical beyond tens of thousands of samples. For large datasets
      consider using LinearSVC

•     Some properties of these support vectors can be found in attributes
       support_vectors_ get support vectors
       support_  get índices of support vectors
       n_support:        get number of support vectors for each class

•     In problems where it is desired to give more importance to certain classes or certain individual
      samples, the parameters class_weight can be used

•     Prediction methods: predict or predict_proba, predict_log_proba
         predict For a one-class model, +1 or -1 is returned.
         proba methosds Compute probabilities of possible outcomes for samples in X. The model needs to have
         probability information computed at training time: fit with attribute probability set to True. The probability model is
         created using cross validation, so the results can be slightly different than those obtained by predict.


                        Machine Learning                                                                                                                          11
