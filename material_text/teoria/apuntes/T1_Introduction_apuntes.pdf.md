# T1_Introduction_apuntes.pdf

## Page 1

Machine learning
                                                                             Chapter 1
                                                                        Introduction

© Universitat Politècnica de Catalunya - BarcelonaTech (UPC), 2025. Tots els drets reservats

## Page 2

COSAS   QUE PURDO     SACAR     DE   AQUI:

1) Course    Overview

2) ML tools
3)   Type    of   LEARNING
                    • Supervised
                     • unsupervised
                     • Reinforcement

## Page 3

Searching for patterns in data is a fundamental problem humans have
been facing throughout history. Millions of years ago, the ability to
classify and identify poisonous plants or dangerous animals was a valuable
skill for our ancestors, and it gave them a clear evolutionary advantage.



                                                                                                 2

## Page 4

Brain support: as an example, prosopagnosia is a cognitive disorder of  face
perception in which the ability to recognize familiar faces, including one's own
face, is impaired, while other aspects of visual processing (e.g., object
discrimination) and intellectual functioning (e.g., decision-making) remain intact.

                                                       Brain areas affected by prosopagnosia


Nowadays, pattern recognition has evolved to automatic algorithms that can be
applied in many scientific and technological fields, such as medical diagnosis,
musicology, business, and financial sciences
                                                                                                             3

## Page 5

Objective
To define learning techniques based on observed data with the
objective of taking automatic smart decisions. The techniques
are applicable to problems of very different nature.



Goals…
• Take better decisions than a human expert
• Reduction of costs

## Page 6

The art of winning an unfair game

                            Billy Beane is the general manager of Oakland
                            Athletics, which has lost another season in the
                            baseball league. In 2002 he decides to relaunch the
                            team and, with the help of the young Harvard
                            graduated economist Peter Brand, will use statistical
                            data to contract the most suitable players, instead of
                            using the reports of experts. Oakland beats an old
                            record of 20 consecutive victories in the Word Series.


Two years later, the Boston
Red Sox used the same
methods and wins the World
Series after 86 years.

Why?


                                                                                                           5

## Page 7

→   Problem    pa   los humimos
Cognitive biases
                                   are   no tiemen    his miquins.
     "prejuicios"
                                                               ↳ + justs
                                                               para decidir



   Which figure is called bouba and which one kiki?

                                                                                       6

## Page 8

7
50 congnitive biases

## Page 9

Fundamental causes of human irrational behavior

- Evolutionary causes: fear of loosing esteem,
   groupthink, conformism, shame,…
- Physiological causes: when we learn, some neurons
   connect but some other existing connections weaken
- Mental sloth
- Unability to manage many variables simultaneously
- Unability to handle basic concepts of probability
   calculus
- Self-interests


                                                                                               8

## Page 10

Traditional use of computers

          Human rules
                                                  Answers
                               Computer
             Data


Machine learning at training phase

             Answers
                                                   Data-based rules
                               Computer
             Data

                                                                                     9

## Page 11

10

## Page 12

Some aplications benefiting from decision taking based
on data analysis…

• Prediction
    Medical diagnose, product recommendation (Amazon, Netflix), future values of
    stock market or currency exchange rates,…
• Pattern classification
    Voice, faces, facial expressions, objets in real scenes, written characters,
    biometric identification, spam detection,…
• Data mining
    Clicks on webpages, searches on Google, …
•   Anomaly detection
    Abnormal credit card transactions, anomalous recordings of sensors in a
    nuclear plant,…
• Understanding of the brain behavior


                                                                                                                   11

## Page 13

12

## Page 14

label
                                                                                                                                          database
                                                                                                                                                                         scalar
                                                                                                                                                                         - vhaelruee(regression problem)
                                                                                                                                         feature         Fig:
                                                                                                                                                                                           (classification
                                                                                                                                            vectors
                                                                                                                                                                                                problem)
                                                                                                                                                                         - discrete

                                                                         Three types of learning


                                   We want to build a machine that learns how to take decisions out of sensorial

                                   data (feature vectors) x1, x2, x3, x4 ,…


                                   There are three main approaches to machine learning:


                                   1.      Supervised learning: the learning rule is provided with the desired

                                           outputs y1, y2, y3, y4 ,… for each given input, and the objective is generating
                                           the right output when fed with a new input.

database

                                   2.      Unsupervised learning: a model is built for the values of x that can be
   ±:*
                                           used to explain some phenomenon, to understand the structure of data, to
                                           predict, to communicate, etc.

    No labels
                                   3.
                                           Reinforcement learning: the machine decides some actions a1, a2, a3,…

                                           affecting the environment, and gets some reward (or punishment) r1, r2 , r3,…
                                           The objective is learning to act in a way that long term accumulated

                                           rewards are maximized.

                                         database
                                                                        Machin                              machine is
                                           ±:*
                                                                                                                                                                                                         13
                                                                                                              rewarded or
                                                                         takes

                                                                       actions
                                                                                                            punished
                                               e    is
                                           No abe
                                                                    (Ail                                          (ri)

## Page 15

Generative-

Adversarial

Learning

## Page 16

Jj =ho                        (Xj)                      Model

                           -                                   will             capture relevant                   characteristics             of       the
                                                                                              model

Description of the supervised learning…


Data base

         – Feature vectors (observations): xi    i=1,…, N

         – Each belonging to one of the c classes (nature states): yi

Objective

         Design a procedure that learns to associate xi and yi through the
         function hq
                                                                          yˆ    h         (x      )
                                                                                                                MODEL
                                                                             j          q        j

         that depends on some parameters q, using the data base and
         optimising some loss function
                                                                                                                                  (cost            function)           Example:

                                                            q        arg min                       ,      ( x)
                                                                                          L y hq                  
                                                                                                                                   MSE =n I Cyi-he (g) ²
                                                                                   q
                                                                                                                                                 5=1
Conditioning
                                                                                                 ①    parameters         optimum         segon         su     error      definido           (MSE)
         Is the statistics of vectors known?

         What are the criteria used to determine the procedure that learns hq?

                                                                                                                                                                                                             15

## Page 17

An example: define a machine that identifies handwritten digits
between 0 and 9?
                                                                                       Ii

                                                                                       ↓
                                                                                   can be
                                                                                    considered

                                                                                    Random
                                                                                     variables

                                                                                    as   they can
                                                                                   be   written
                                                                                 randomly      depending
                                                                                   on   many     things.
The decision algorithm will select one or another digit without explicit
rules, but learning from examples. What are in this case xi and yi?

                                                                                                          16

## Page 18

-   ¥:]

             Two main types of supervised learning…

                                                                          x2
             Classification
①
             The desired outputs yi are discrete
             class labels. The goal is to classify
             new inputs x correctly.

                                                                                                           x1

             Regression
             The desired outputs yi are continous
②
             valued. The goal is to predict the
             output correctly for new inputs.


                                                                                                                                      17

## Page 19

Practical examples

Example 1: Symbol detection in a Gaussian communication channel
                                                                                                                              XI, i
                                                                                                                         =
                                                                                                                              xa.:]
Processing:
Down-conversion and
                                                                                                                        Yie        4. QAM
matched filters
Feature extraction:
I/Q Sampling
Decision: MAP detection



                                                                                                                                             18

## Page 20

Example 2: Classification of salmons or sea bass

Features are extracted the CCD image (e.g. brightness, length, width)
and a computer takes decisions that are executed by the robot.
                                                                                                  Xs, i]
                                                                                              =/
                                                                                                ✗ sb, i

                                                                                                     scum
                                                                                         fit
                                                                                                   SEA BASS



                                                                                                         19

## Page 21

Example 3: Diagnose of heart disease
  Data base SHEART

  Feature vectors (blood analitics, tobacco, family history, obesity,
  alcohol consumption, age, etc.) can be used to
         • Predict the risk of a heart attack onset.
         • Identify the most relevant features for prediction.


                                                                                                         20

## Page 22

SHEART. Sample of males in a heart-disease high-risk region
of the Western Cape, South Africa.

          • sbp               systolic blood pressure
          • tobacco           cumulative tobacco (kg)
          • ldl               low density lipoprotein cholesterol
          • adiposity
          • famhist           family history of heart disease (Present, Absent)
          • typea             type-A behavior
          • obesity
          • alcohol           current alcohol consumption
          • age               age at onset
          • chd               response, coronary heart disease


sbp       tob       ldl       Adip. fa            A         Ob.       alc       age

160         12      5.73 23.11              1       49      25.3 97.2             52

                                                                                                          21

## Page 23

Scatter plot of SHEART
None of the features
is Gaussian!


                                                                                                             22

## Page 24

Example 3: Diagnose of prostate cancer

Search for correlation between the
prostate specific antigen (PSA) and
variables that may help in predicting the
cancer condition:

  • log cancer volume (lcavol)
  • log prostate weight (lweight)
  • age
  • log benign prostatic hyperplasia (lbph)
  • seminal vesicle invasion (svi)
  • Gleason score (gleason)
  • percent of Gleason scores 4 or 5 (pgg45)



                                                                                                               23

## Page 25

Example 4: PHONEME data base

Sampling freq. = 8KHz
Log Spectrum
aa      ao     dcl      iy        sh
695   1022  757    1163   872
Feature vector size = 64

                                                                                                                                                                     24

## Page 26

Scatter plot

                                                                                                      25

## Page 27

Example 5: Biometrics

                                                                                                          26

## Page 28

Example 6: Classification of spam email
           Text file → Statistics of words/characters → Clasiﬁcation


                                                                                                           28

## Page 29

Example 7: Browsers

                                                                                                           29

## Page 30

Example 8: Face recognition(Facebook), smile recognition(photo cameras)

Audio clips (Shazam)
                                                                                                           30

## Page 31

Example 9: Robotics, recognition of movements

                                                                                                           31

## Page 32

Example 10: Reinforcement learning

                                                                                                           32

## Page 33

Example 11: Recommendation systems (Amazon, Netflix)

                                                                                                           33

## Page 34

Example 12: Crowdsourcing

                                                                                                           34

## Page 35

Example 12: Natural language applications

                                                                  Amazon’s Alexa

                                                                                                           35

## Page 36

Example 13: Forecast of hipoglucemia on mobile devices

                                                                                                           36

## Page 37

Example 14: Generative intelligence

                                                                                                                        37

## Page 38

Some applications per demand sector

                                                                                                                            38

## Page 39

Some applications per demand sector

                                                                                                                             39

## Page 40

Main AI companies…

                                                                                                                             40

## Page 41

Almost any Internet-based company use machine learning: the business is no
longer in owning the physical asset, but on how to manage it smartly.


                                                                                                            41

## Page 42

Main world-wide investors

                                                                                                                             42

## Page 43

Cycles for new technologies (2022)

## Page 44

Cycles for new technologies (2023)

## Page 45

Other valuable skills in data science engineering
                                 (that will not be covered in this course)

                        • R/Python programming languages
                        • Deep learning tools (TensorFlow, Theano, Caffe)
pose
                        • SQL and MySQL
veri.
                        • Data visualization tools (Tableau, Spotfire, Carto…)
                        • Data warehousing (Sparkle, Hadoop, Pig, Hive, MapReduce, Flume)


                                                                                                                               50

## Page 46

51

## Page 47

A posible software architecture for data analysis

                                                                                                   52

## Page 48

Pre-processing

                                                                                              Course overview
                                              Techniques

                                            PCA (lecture 3)
      Feature                               MDA (lecture 3)

     selection




                                                  Density function
                                                                                          Classifier
Classification
                                                       for classes


                                                                                                                LDA
                                                                                    Linear discriminant
                                                      Parametrized
                                                                                 Quadratic discriminant1          GDA
                                                         Gaussian
                                                                                          (lecture 2)


                                                                                  K-nearest neighbours2
                                                    Non-parametric                       Fuzzy logic
                                                                                          (lecture 4)                  1. Useful only if covariance
                                                   NO Hyper parameters
                                                                                                                         matrices are not rank
                                                                                                                         deficient.
                                                                                             SVM3                                                               even if

                                                                                      Neural networks3                 2.Useful with the number of
                                                        Unknown
                                                                                                                                                           features ≥    samples
                                                                                                                         features is very large, even
                                                                                       Decision trees4
                                                                                                                         larger that the number of
                                                        hyp r parameters                  (lecture 4)
                                                                                                                         training vectors.

                                                      Parametrized                         K-means                     3. Imposes a structure to the
                                                         Gaussian                         (lecture 6)                    classifier irrespective of the
                                                                                                                         training data base.

                                                                                          Clustering                   4.Useful when non-numeric
                                                        Unknown
                                                                                          (lecture 6)                    features are present.
Supervised
Unsupervised

## Page 49

Resources

Atenea: Handouts, Exercises, Practice in lab

Labs: Software in Python

Data bases
    Awesome Public Datasets: https://github.com/awesomedata/awesome-public-datasets
    Dept. of Statistics at Stanford Univ.: https://web.stanford.edu/~hastie/ElemStatLearn/
    http://archive.ics.uci.edu/ml/
    https://web.stanford.edu/~hastie/ElemStatLearn/data.html
    http://www.cmaterju.org/cmaterdb
    https://www.kaggle.com/datasets
    https://physionet.org/physiobank/database/

Open competitions
     http://www.kdd.org/kdd-cup
     http://www.kaggle.com/competitions
     https://datahack.analyticsvidhya.com/contest/all/
     https://signalprocessingsociety.org/get-involved/signal-processing-cup

MOOC
     https://www.coursera.org/learn/machine-learning
                                                                                                          54

## Page 50

References

[Duda, 2001] R. O. Duda, P. E. Hart, D. G. Stork. “Pattern
Classification”, Ed. Wiley Interscience, 2002.

[Bishop, 2006] C. M. Bishop, “Pattern Recognition and
Machine Learning”, Springer, 2006.

[Goodfellow, 2016] I. Goodfellow et al, “Deep Learning”, The
MIT Press, Cambridge, MA, 2016

[Hastie, 2001] T. Hastie et al, “The Elements of Statistical
Learning Springer”, Verlag, 2001

[Theodoridis, 2015] S. Theodoridis, “Machine Learning”,
Academic Press, 2015

[Bishop, 2024] C. M. Bishop, “Deep Learning: Foundations and
Concepts”, Springer, 2024.

[Murphy, 2012] K. P. Murphy, “Machine Learning. A
Probabilistic Perspective”, The MIT Press, Cambridge, MA, 2012

[Kuncheva, 2004] L. I. Kuncheva, “Combining Pattern
Classifiers: Methods and Algorithms”, John Wiley, 2004
