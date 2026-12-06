# ML_Lab0_Slides_2026.pdf

## Page 1

Machine Learning from Data



      Laboratory Sessions
             Montse Nájar
         montse.najar@upc.edu
    TSC - Campus Nord – D5 - 117

## Page 2

Lab sessions: organization & work


Lab work
•  10 assignments + final competition
•  Material in Atenea: slides, assignment description, Colab notebooks, report template, quiz



Teamwork vs Individual work
•  Students form teams of 2 (optional) → work together in class and for the competition
•   Fill in the shared spreadsheet with names & emails
•  Evaluation is individual:
     • Quizzes (all labs)





                                                                                                                  2

## Page 3

Lab Sessions: Flow & Evaluation

In-class (weekly session)
•  Short presentation of new Lab n
•  Questions/answers on previous Lab n–1
•  Quiz of Lab n–1 (individual)
•  Start working on Lab n in teams


At home
•  Complete Lab n: run notebooks, experiments, report questions, prepare quiz (team or
   individual)

Evaluation
•  Quizzes in Atenea: 30%
•  Competition (participation & report): 25%
•  Attendance is compulsory



                                                                                                                3

## Page 4

Course Evaluation

Components of the final grade
•  Laboratory quizzes → 30%
•  Competition (participation & report) → 25%
•  Final exam → 45%



Important
•  Attendance at lab sessions is compulsory
•   All activities above must be completed





                                                                                                                4

## Page 5

Lectures’ Topics





                                                                     5

## Page 6

Lab Schedule

•  Group 11  - Thursday 15:00 – 16:00
•  Group 13  - Thursday 14:00 – 15:00


                Date           Session                                                    Quiz

                sep 17         Lab0: Exploratory data analysis (EDA)

                   oct 1           Lab0: Exploratory data analysis (EDA)

                   oct 8           Lab1: MAP for Gaussian data (LDA/QDA)                     Lab0

                   oct 15          Lab2: Dimensionality reduction: PCA and MDA                 Lab1

                   oct 22          Lab3: Feature selection                                   Lab2

                   oct 29          Lab4: K Nearest neighbours / Feature scaling                  Lab3

              Nov 5          Lab5: Cross-validation                                    Lab4

               nov 12         Lab6: Support Vector Machines                             Lab5

               nov 19         Lab7: Neural networks                                    Lab6

               nov 26         Lab8: Decision trees                                      Lab7

               dec 3          Lab9: Ensembles                                        Lab8

               dec 10         Lab10: Competition                                       Lab9

               dec 17         Lab10: Competition


                                                                                                                      6

## Page 7

How to work in the labs



1. Launch a web browser (Chrome recommended)
2. Login with your UPC Google account
3. Download Lab zip file from Atenea, unzip → make a copy of colab notebooks (*.ipynb) to
   your own Google Drive
4. Work directly in your copy of the notebooks

## Page 8

Useful references

Google Colab
•  Quick start: https://colab.research.google.com/notebooks/intro.ipynb
•  FAQ & tips: https://research.google.com/colaboratory/faq.html

Python
•   Official tutorial: https://docs.python.org/3/tutorial/
•  Learn by examples: https://www.learnpython.org/
•  Whirlwind Tour of Python (free book): https://github.com/jakevdp/WhirlwindTourOfPython
•   https://colab.research.google.com/github/cs231n/cs231n.github.io/blob/master/python-colab.ipynb

Core libraries
•  NumPy (quickstart): https://numpy.org/doc/stable/user/quickstart.html
•  Pandas (10-min intro): https://pandas.pydata.org/pandas-docs/stable/user_guide/10min.html
•   Matplotlib (tutorials): https://matplotlib.org/stable/tutorials/index.html
•  Seaborn (tutorial): https://seaborn.pydata.org/tutorial.html
•   scikit-learn (getting started): https://scikit-learn.org/stable/getting_started.html



                                                                                                                8

## Page 9

Lab 0 – Session1

    Exploratory data analysis
Confidence intervals for the mean
 Hypothesis tests for Gaussianity





                                                                                         9

## Page 10

Outline


1.  Introduction
2.  Dataset: EnfX
3.  Scatter plots
4.  Histograms
5.  Moments
6.  Quantiles, boxplots, qqplots
7.  Confidence intervals
8.  Hypothesis test
9.  Lab0 tasks





                                                                                                       10

## Page 11

Introduction

      Exploratory data analysis helps to understand and summarize a dataset before applying any
     machine learning model. It can be used to analyse the distribution of features and, in particular, to
     decide whether we may assume a normal distribution.



      Analysis:
        - Histograms, comparison with a Gaussian distribution.
        - Cumulative histogram, comparison with a cumulative Gaussian.
        - Moments: mean, variance, skewness, kurtosis
        - Distribution plots: normplot o qqplot
        - Confidence intervals for distribution parameters.Gaussianity     - Hypothesis test: given a confidence level, decide whether the sample distribution follows a
     Gaussian distribution.


      Additionally, scatter plots for pairs of classes are useful to analyse the separability of the classes
      Separability



                                                                                                                        11

## Page 12

EnfX dataset

Goal: Determine if one person is affected by a disease X

A dataset is created gathering information from N= 1000 subjects (healthy and sick).

For each subject there is a vector of dimension d=4 containing the following information:
-  Age: 40 ≤ v(1) ≤ 70
-  Average blood pressure: 6 ≤ v(2) ≤ 16
                                                      4 features-   Cholesterol level: 1 ≤ v(3) ≤ 3,5
-  Weight (Kg) / height (m): 30 ≤ v(4) ≤ 80


For each subject there is a label = 1 (sick) / 0 (healthy)                                                       2 clases

        Example:

            Age      Average blood pressure    Cholesterol     Weight/Height

                  50                    12            2                35

           We will use this dataset to illustrate the different EDA tools

                                                                                                        12

## Page 13

Scatter plots


A scatter plot shows all dataset elements by pairs of features and grouped by classes in a single figure



              Age


                Average blood

                 pressure


                  Cholesterol




                 Weight/Height


                                 Age       Av. BP   Cholesterol   W/H




                                                                                                           13

## Page 14

How to diagnose if a person is affected by a disease X or if has high risk of developing the disease
(H1 hypothesis) ?



                                                H2
                             <
           Pr(H1 x(1),x(2),...,x(d))    Pr(H2 x(1),x(2),...,x(d))       Maximum a posteriori criterion                             >
                                                   H1

           Pr(H1 x(1),x(2),...,x(d)) =
                                               f (x(1),x(2),...,x(d) H1)Pr(H1)          =
                       f (x(1),x(2),...,x(d) H1)Pr(H1) + f (x(1),x(2),...,x(d) H2)Pr(H2)


 ¿Are f (.|H1) and  f (.|H2) Gausian functions?

   If they are Gaussian, we can apply the classification techniques studied in Unit 2.1



                                                                                                           14

## Page 15

Gaussianity test for features using histograms


                                         healty                             sick
                                          Sanos                              Enfermos
                              50                                 50

Histogram                                                            age
It counts the               020       40       60       80       020    40    60    80    100
                                            edad                                edadnumber of                100                                 50

                              50observations that                                              Avg BP
fall into each bin                               0                                  0
                                0       5       10       15        5       10       15       20
                                             Tens                                 TensIt graphically             50                                 50
represents the                                                                             cholesterol
frequency                               0                                  0
distribution of the      100 0       1       2       3      50 1       2       3       4                                                Cole                                  Cole
dataset                              50                                   W/H

                               0                                  0
                                20       40       60       80        40       60       80      100
                                             PeAl                                PeAl

     The first feature (age) does not follow a Gaussian distribution


                                                                                               15

## Page 16

Gaussianity test for features using the cdf


                                                healty                                 sick

                                                                    age
        X £ xFX (x) = Pr {               }


Cumulative Density                                                                  Avg BP
Function

Cumulative histogram

Blue: feature cdf
                                                                                       cholesterol
Red: Gaussian fit


                                                          W/H



                The first feature (age) does not follow a Gaussian distribution


                                                                                                              16

## Page 17

Moments

                                                                         Skewness: asymmetry
Mean     Mean(x) = m1 = m= E éë x ùû


                                                 2                              2                            é        ùVariance  Var(x) =s = E  x - m  =                                   (       )    m2                                                         ëê                 ûú


                                                       3                                 é        ù               Kurtosis (-3): tailedness                   E  x - m                                         (       )                  m3               ëê                 ûúSkewness  Sk(x) =      =
             s3                m2 m2

                               é          4 ù                  E  x - m                                       (       )                 m4             ëê                 ûúKurtosis   K(x) =     =
                                  2   s4                         ( m2 )




           If x es Gaussian, then Sk(x)=0 and K(x) - 3 =0 (note that these are not
        sufficient conditions for gaussianity)                                                         17

## Page 18

Moments
Example

                       healtySanos                              Enfermossick
              0                                  0

                                                             -0.2               -0.2

                                                             -0.4
               -0.4
                                                             -0.6                                   KURTOSIS                                                                                                                                  KURTOSIS
               -0.6                                                             -0.8

               -0.8                                           -1
                   1   2   3   4                     1   2   3   4


               0.8                                  0

               0.6                                         -0.1

               0.4                                         -0.2

               0.2                                         -0.3                                   SKEWNESS                                                                                                                                  SKEWNESS
              0                                         -0.4

               -0.2                                         -0.5
                   1   2   3   4                     1   2   3   4



   1. Age             2. Average blood pressure   3. Cholesterol                4. Weight/Height


                                                                                          18

## Page 19

Quantiles

•  Quantiles are cut points dividing the range of a probability distribution into continuous intervals
   with equal probability or dividing the observations in a sample in the same way.

•  For a sample: q-quantiles are values that partition a finite set of values into q subsets of (nearly)
   equal sizes. There are q-1 of the q-quantiles, for each integer k, 0 < k < q.


 Examples:
•   quartiles divide the distribution in four parts (Q1 25%, Q2 50%, Q3 75% of data)
•   percentiles divide the distribution in one hundred parts (Q1 =25 th percentile…)
.





                                                                                                             19

## Page 20

Boxplots


                                               IQR: Interquartile Range

                                       Q1: 25th percentile, Q3= 75% percentile

                                     healty                                                              ill
                                                                                                 outliers
Boxplot of a
nearly normal
distribution

                 “minimum”                                             “maximum”
                 Q1-1.5*IQR                                             Q3+1.5*IQR




 Pdf of a normal
 distribution





                                                                                                     20

## Page 21

Boxplots



"notch”
narrowing of the box around the median
Notches offer a rough guide to                                                                                         The notch= 95%
significance of difference of medians                                                                      confidence Interval of
(if there is no overlap, there is evidence                                                                       the median
of statistically significant difference
between medians)





  Variable width:
  box width proportional to the square
  root of the size of the group





                                                                                                                  21

## Page 22

Quantile-quantile plot

•  A quantile-quantile plot (q-q plot) is a graphical method for comparing two probability distributions by
    plotting their quantiles against each other.


      First, the set of intervals for the quantiles is chosen. A point (x,y) on the plot corresponds to one of the quantiles of
     the second distribution (y) plotted against the same quantile of the first distribution (x)


        If the two distributions are similar, the points in the q-q plot will approximately lie on the line y=x. If the distributions
     are linearly related, the plots will approx. lie on a line, but not necessarily on the line y=x.





                                                                                                                                                                                                         If samples follow a Gaussian
•   To compare the sample distribution with a Gaussian distribution                          disstribution we should get a line
- sort the n samples in ascending order x1, x2, …xn
                                                                                      Quantiles of input samples
- compute quantiles of a normal distribution for k=1, 2, …, n
                                                                               kx
                                        −1  k − 0.5                     q = F                                          k               
                                     n                                                    if samples are
                                                                                     not Gaussian

- plot values of x1,…, xn against q1,…,qn
                                                                                                                       kq
                                                                                 Gaussian quantiles
                                                                                                             22

## Page 23

Quantile-quantile plot


Example

                                                          healty                                                                                                                 Sanos                                      sickEnfermos
                                                                                             0.999                                                                                             0.997                                                                                    0.9990.997
                                                                                               0.990.98                                                                                       0.990.98
                                                                                               0.95                                                                                       0.95
                                                                                               0.90                                                                                       0.90
                                                                                               0.75                                                                                       0.75
                                                                                               0.50                                                                                       0.50
                                                                                               0.25                                                                                       0.25       Norm Plot:                                                                                                                             Probability  0.10                                                                                                                                                                                                                                                                                                                                                                                                            Probability  0.10
                                                                                               0.05                                                                                       0.05

                                                                                                                                                                                      0.003                                                                                             0.003                                                                                                                                                                                      0.001                                                                                             0.001           representation                      0.020.01                                                                                       0.020.01
                                                                                         40       45       50       55       60       65       70                        40       45       50       55       60       65       70
                                                                                                                     edad                                                                             edad            of quantiles                             0.999                                                                                             0.997                                                                                    0.9990.997
                                                                                               0.990.98                                                                                       0.990.98
                                                                                               0.95                                                                                       0.95
                                                                                               0.90                                                                                       0.90
                                                                                               0.75                                                                                       0.75
                                                                                               0.50                                                                                       0.50
                                                                                               0.25                                                                                       0.25                                                                                                                                                                                                                                                                                                                                                                                                                                                    Probability  0.10                                                                                                                                                                                                                                                                                                                                                                                                            Probability  0.10
                                                                                               0.05                                                                                       0.05
                                                                                               0.020.01                                                                                       0.020.01
                                                                                                                                                                                      0.003                                                                                             0.003                                                                                                                                                                                      0.001                                                                                             0.001
                                                                                       5      6      7      8      9     10     11     12     13                          9     10     11     12     13     14     15     16     17
                                                                                                                         Tens                                                                                Tens

                                                                                             0.999                                                                                             0.997                                                                                    0.9990.997
                                                                                               0.990.98                                                                                       0.990.98
                                                                                               0.95                                                                                       0.95
                                                                                               0.90                                                                                       0.90
                                                                                               0.75                                                                                       0.75
                                                                                               0.50                                                                                       0.50
                                                                                               0.25                                                                                       0.25                                                                                                                                                                                                                                                                                                                                                                                                                                                    Probability  0.10                                                                                                                                                                                                                                                                                                                                                                                                            Probability  0.10
                                                                                               0.05                                                                                       0.05
                                                                                               0.020.01                                                                                       0.020.01
                                                                                                                                                                                      0.003                                                                                             0.003                                                                                                                                                                                      0.001                                                                                             0.001
                                                                                                             1.2     1.4     1.6     1.8     2      2.2     2.4     2.6                             1.8     2      2.2     2.4     2.6     2.8     3      3.2     3.4
                                                                                                                               Cole                                                                                    Cole

                                                                                             0.999                                                                                             0.997                                                                                    0.9990.997
                                                                                               0.990.98                                                                                       0.990.98
                                                                                               0.95                                                                                       0.95
                                                                                               0.90                                                                                       0.90
                                                                                               0.75                                                                                       0.75
                                                                                               0.50                                                                                       0.50
                                                                                               0.25                                                                                       0.25                                                                                                                                                                                                                                                                                                                                                                                                                                                    Probability  0.10                                                                                                                                                                                                                                                                                                                                                                                                            Probability  0.10
                                                                                               0.05                                                                                       0.05
                                                                                               0.020.01                                                                                       0.020.01
                                                                                                                                                                                      0.003                                                                                             0.003                                                                                                                                                                                      0.001                                                                                             0.001
                                                                                              35     40     45     50     55    60     65     70     75                         45     50     55     60     65     70     75     80     85
                                                                                                                       PeAl                                                                              PeAl

                                                                                                                23

## Page 24

Confidence interval for the mean

•  Goal: estimate the unknown population mean μ from a sample


•  A confidence interval gives a range around the sample mean ҧ𝑥that is likely to contain μ

              x

•  Confidence level (1–α): probability that the interval contains μ (e.g. 95%, 99%).


•  Significance level (α): probability that μ lies outside the interval (e.g. α = 0.05 for a 95% CI).


•  Suppose a sample has been randomly selected from a random process with unknown parameters μ , σ
                                       æ       s         s ö
•  Then de confidence interval is    x - t*    ,x + t*                                                                              èç      n       n ø÷
      where ҧ𝑥= sample mean, s =sample std, n = sample size, and t* is such that P t £ -t* = a/ 2                                                                                                          (        )
       for a t-student distribution with n-1 degrees of freedom,



                                                                                                                 24

## Page 25

Confidence interval for the mean


• The sample mean ҧ𝑥is our best estimate of μ.
• The confidence interval gives a band around ҧ𝑥where μ is likely to fall.
• At 50% confidence, there is a 50% chance (α = 0.5) that μ lies outside.
•  If we repeated sampling many times, about 50% of the intervals would capture μ.





                                                   Each row of points is a sample from the same normal distribution.
                                                 The colored lines are 50% confidence intervals for the population mean μ.
                                                            At the center of each interval is the sample mean marked with a diamond.
                                                 The blue intervals contain μ, and the red ones do not.
                                                   50 % of all intervals (blues) have the population mean.





                                                                                                             25

## Page 26

Normality tests

•  Normality tests are used to determine if a simple is well modelled by a normal distribution
    –  H0: the sample has a normal distribution.
    –  H1: the sample does not have a normal distribution.

We will use
•  Shapiro-Wilk test: scipy.stats.shapiro
Tests whether a data sample has a normal distribution
Returns the test statistic and p-value
If the p-value is smaller than the significance level, the null hypothesis is rejected


•  Anderson Darling test: scipy.stats.anderson
Tests whether a data sample has a particular distribution (normal, exponential, logistic, Gumbel).
It provides a set of critical values that depend on which distribution is being tested against


For the normal distribution, critical values provided are 15%, 10%, 5%, 2.5%, 1%.
Returns the test statistic, a list of critical values, a list of significance levels
If the returned statistic is larger than these critical values then for the corresponding significance level, the null hypothesis that the
data come from the chosen distribution can be rejected

                                                                                                              26

## Page 27

Lab0 Tasks

•  Material
    – Lab guide
             •  Mlearn_lab0_guide.pdf
    – Report template (to write down answers -> needed for quiz)
             •  Mlearn_lab0_report.docx
    – Notebooks
             •  Mlearn_lab0_1.ipynb:                 EDA on random data
             •  Mlearn_lab0_2.ipynb:                 EDA on Iris dataset
    – Dataset
          ▪iris.csv

•  Tasks:
    a.  Mlearn_lab0_1.ipynb and Mlearn_lab0_2.ipynb: answer questions





                                                                                                              27

## Page 28

Lab0 Tasks

Tasks:

b. Create a new Colab Notebook: Mlearn_lab0_3_yourname.ipynb.

•  Choose one feature (among the four available), write the code to compute the feature mean and
   confidence intervals at confidence levels 95%, 99% and 99.9% for the three classes.

   Compute the confidence values:

    (a) ‘Manualy’, computing the t-critical values, sample mean and sample standard deviation
    (b) using the Python function stats.t.interval( )


•  Write the code to conduct the following hypothesis tests, using the Shapiro-Wilk test and the Anderson
   Darling test, for all the features K and classes J.
    Null hypothesis: H0: feature K from class J comes from a Gaussian distribution at the significance level a

    For each test complete the corresponding table with the decisions (acceptance/rejection) for the null hypothesis H0
    and the p-value or the critical and statistic values, respectively, for a = 0,05 and a = 0,01
    Explain the meaning of the p-value / critical value and interpret the results accordingly.




                                                                                                             28

## Page 29

Lab0 Iris Dataset



iris = pd.read_csv("iris.csv")
iris.head() # print first rows


Dataset information and descriptive statistics
     iris.head()
      iris.tail()
     iris.dtypes
      iris.info()
     iris.describe()


Useful libraries
    Pandas, Seaborn, NumPy, Matplotlib, SciPy

## Page 30

Lab0 Iris Dataset

Histograms / Visualization with seaborn





Scatterplots                                   Boxplots
