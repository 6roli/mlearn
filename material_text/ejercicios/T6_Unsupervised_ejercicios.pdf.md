# T6_Unsupervised_ejercicios.pdf

## Page 1

Exercises MLEARN


Chapter 6. Unsupervised learning













                                                                                                           February 2025

## Page 2

Exercise 1
Identifiability of parametric methods in unsupervised learning is possible if different
parameters yield different likelihood functions for the observed data, that is:


with




This is not always the case. Prove that given a binary simmetric channel:








the identifiability of the mixture density:



is   not    posible:      given     prior     probabilities


Exercise 2
Generalize       the   K-means        clustering      algorithm       for   Gaussian       cluster     in the    case    that
covariance matrices are equal for each cluster but non-diagonal.

Exercise 3
In the fuzzy K-means algorithm, explain how to provide an estimator for the a-posteriori
probability:



Explain the role of parameter b associated to the algorithm. Explain how the classification
is impacted by the use of taking b = 0, b = 1 or b > 1.

Exercise 4
In the evaluation of the mean of a cluster of a group of vectors, show the following
variations of the mean when moving one vector xˆ                         from one cluster Di to another Dj:



                                                                                                                             2

## Page 3

1                          1
with mi     =          xk  and  mj     =           x k.
               ni                        nj  
                 xkDi                       xkDj

Exercise 5
In the analysis of the objective function when doing clustering,

                                                                                     *
     1)   Prove that the increment in the objective function                       Jj  −  Jj   when including the
          sample xˆ     in the cluster j is:






     2)   Prove that the increment in the objective function                                   when removing the
          sample xˆ     from the cluster j is:





     3)   Under which condition we decide to move the sample from cluster i to cluster j?

Exercise 6
A company wants to segment its customers based on two features:
     •    x1: yearly spending on online shopping (normalized)
     •    x2: frequency of purchases per month (normalized)

The following dataset is available:

                                        Customer x1          x2
                                              A         1    1
                                              B        1.5   2
                                              C         3    4
                                              D         5    7
                                              E        3.5   5
                                              F        4.5   5
                                              G        3.5 4.5

                                                                                                                        3

## Page 4

1) K-means initialization. Assume that K-means clustering is applied with K=2. The
initial centroids are:  1(0) = (1,1),  2(0) = (5,7). Using Euclidean distance:
    - Assign each point to the nearest centroid.
    - Compute the updated centroids after the first iteration.

2) Second iteration of K-means. Using the centroids obtained in question 1:
    - Reassign the points.
    - Determine whether the algorithm has converged.

3) What is the objective minimized by K-means?
4) Mention two disadvantages of K-means clustering.



















                                                                                                        4

## Page 5

Solutions
Exercise 1
                                            x           1−x         x           1−x
Departing from: Pr          x     =  P      (1−)         +  P     (1−)         and defining
                           (     )      0  0         0          1 1          1
                                                    , we can plug them back to the model to have the
system of equations:


It is clear that both equations are the same and then we cannot uniquely identify the two
unknown parameters.
Exercise 2
Inspired by the EM algorithm, we need to classify samples on each step and then update
the centroids and the covariance matrix:







Exercise 3
As described in the slides of chapter 10, the larger is the value of b, the lower is the impact
of samples far from the centroids in the computation of new centroids. b=1 yields the
standard k-means. b=0 is ineffective as it is providing the same values for all centroids.
Exercise 4
We just need to split the sample mean equation to obtain the recursive expression:





We can proceed likewise the centroid of the cluster acquiring a sample.

                                                                                                                      5

## Page 6

Exercise 5

    1)   and 2). Use the trick of exercise 4 to obtain the desired result.
    3)   By comparing the equations obtained in 1) and 2) it is clear that moving a samples
         from cluster i to cluster j is advantageous if the following inequality holds:




Exercise 6

1) First iteration.    We compute the Euclidean            distance from      each point to     the two
centroids.

Distances and assignments
Point A = (1, 1)
    •    To (1): 0
    •    To ( 2): 7.21
Assignment: Cluster 1

Point B = (1.5, 2)
    •    To ( 1): 1.12
    •    To ( 2): 6.10
Assignment: Cluster 1

Point C = (3, 4)
    •    To ( 1): 3.61
    •    To ( 2): 3.61
Tie case. Assign to Cluster 1 (arbitrary tie-breaking rule).

Point D = (5, 7)
    •    To ( 1): 7.21
    •    To ( 2): 0
Assignment: Cluster 2

Point E = (3.5, 5)
    •    To ( 1): 4.72
    •    To ( 2)=2.5
Assignment: Cluster 2

Point F = (4.5, 5)
    •    To ( 1): 5.32
    •    To ( 2): 2.06
Assignment: Cluster 2

Point G = (3.5, 4.5)
    •    To ( 1): 4.30
    •    To ( 2): 2.92
Assignment: Cluster 2


                                                                                                        6

## Page 7

Cluster assignments after iteration 1
     •    Cluster 1: A, B, C
     •    Cluster 2: D, E, F, G

Updated centroids
Cluster 1 centroid:  1=(1.83, 2.33)

Cluster 2 centroid:  2=(4.125, 5.375)


2) Second iteration. We recompute assignments using:

 1=(1.83,2.33),  2=(4.125,5.375)

After recomputing the distances:
     •    A → Cluster 1
     •    B → Cluster 1
     •    C → Cluster 1
     •    D → Cluster 2
     •    E → Cluster 2
     •    F → Cluster 2
     •    G → Cluster 2
Assignments do not change. Therefore, the algorithm has converged.

3) K-means minimizes the within-cluster sum of squared distances:




4) Possible answers:
     1.   The number of clusters (K) must be chosen beforehand.
     2.   Sensitive to initialization.
     3.   Sensitive to outliers.
     4.   Assumes approximately spherical clusters.
     5.   Can converge to local minima.









                                                                                                                             7
