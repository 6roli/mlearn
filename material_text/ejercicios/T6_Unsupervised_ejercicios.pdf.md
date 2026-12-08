# T6_Unsupervised_ejercicios.pdf

## Page 1

Exercises MLEARN


Chapter 6. Unsupervised learning





                                      February 2025

## Page 2

Exercise 1
Identifiability of parametric methods in unsupervised learning is possible if different
parameters yield different likelihood functions for the observed data, that is:
                           f x  ( x θ )   f x  ( x θ ' )      =  1 ,...,  c 
with
                                                   c
                                                   f                                              Pr                                                                  (                    j )                                  x j ,  j )                              f x  ( x  ) =                                                  x j ,  j (
                                                                                 j =1

This is not always the case. Prove that given a binary simmetric channel:





the identifiability of the mixture density:

                                                      x          1− x         x          1− x                  Pr ( x  ) = P00  (1 − 0 )  + P11  (1 − 1 )

is  not  posible:  given  prior  probabilities  P0 , P1 ,  and some  output  observations,
Pr ( x = 0  ) and Pr ( x = 1  ) we cannot identify individual i, only the sum  + .

Exercise 2
Generalize the K-means clustering algorithm for Gaussian cluster in the case that
covariance matrices are equal for each cluster but non-diagonal.

Exercise 3
In the fuzzy K-means algorithm, explain how to provide an estimator for the a-posteriori
probability:
                                                  ˆPr xi    k , θˆ                                        

Explain the role of parameter b associated to the algorithm. Explain how the classification
is impacted by the use of taking b = 0, b = 1 or b > 1.

Exercise 4
In the evaluation of the mean of a cluster of a group of vectors, show the following
variations of the mean when moving one vector  ˆx from one cluster Di to another Dj:





                                                                      2

## Page 3

xˆ  Di  xˆ  D j
                                            xˆ − m j               xˆ − m i            m j = m j +      m i = m i −
                             n j + 1             ni − 1
                    n j  n j + 1         ni  ni − 1

                              x k .with m i = n1i               x k and m j = n1j 
                  x k Di                       x k D j

Exercise 5
In the analysis of the objective function when doing clustering,

    1) Prove that the increment in the objective function J j * − J j when including the
      sample  ˆx in the cluster j is:

                                       2              2
                 x − m j  + xˆ − m j  =           J j = 
                        xD j

                                                     2
                                                                            2                         xˆ − m j         n j
                                                      xˆ − m j                 x − m j −       +  n j +1 (                                      xˆ − m j )  = J j + n j +1           =                                                              n j             2                        xD j         n j + 1

    2) Prove that the increment in the objective function J j * − J j when removing the
      sample  ˆx from the cluster j is:


                                               2               2
                     x − m i  − xˆ − m i  =                J i * = 
                               xDi

                                                           2
                                                                                  2                            xˆ − m i         ni                                                         xˆ − m i                     x − m i +       −  ni −1 (                                         xˆ − m i )  = J i − ni −1               =                                                           ni             2                               xDi         ni − 1

    3) Under which condition we decide to move the sample from cluster i to cluster j?

Exercise 6
A company wants to segment its customers based on two features:
    •   x1: yearly spending on online shopping (normalized)
    •   x2: frequency of purchases per month (normalized)

The following dataset is available:

                        Customer x1  x2
                   A    1  1
                    B    1.5 2
                    C    3  4
                   D    5  7
                      E     3.5 5
                        F     4.5 5
                   G    3.5 4.5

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

                                               x          1− x         x          1− xDeparting from: Pr ( x  ) = P00  (1 − 0 )  + P11  (1 − 1 )   and defining
Pr ( x = 0  ) = ,Pr ( x = 1  ) = 1 − , we can plug them back to the model to have the
system of equations:
 = P0 (1 − 0 ) + P1 (1 − 1 )
− 1 = P00 + P11

It is clear that both equations are the same and then we cannot uniquely identify the two
unknown parameters.

Exercise 2

Inspired by the EM algorithm, we need to classify samples on each step and then update
the centroids and the covariance matrix:



                                                    1                                                                                         ˆ −1                                 1   ( x k − μˆ i )T Cˆ −                                               ( x k − μˆ i )  ( x k − μ                                                                   ˆ  j )T C                                                                              ( x k − μ                                                                                    ˆ  j )  j    i    Pr                      ˆ  (i x k , μ                 ˆ i ) =
                                 0                         otherwise

                                                                                         i    Pr                 Pr      ˆ i =                       ˆ  (i x k , μ                                   ˆ i ) = n           1 n           n k =1             n
        1   n
             Pr                  ˆ  (i x k , μ                              ˆ i ) x k   μˆ i =        ni  k =1
       1  c   n                                        T
  C               Pr                                           ˆ i )( x k − μˆ i )                    ˆ  (i x k , μ                                ˆ i )( x k − μ      ˆ =        n  i =1 k =1

Exercise 3

As described in the slides of chapter 10, the larger is the value of b, the lower is the impact
of samples far from the centroids in the computation of new centroids. b=1 yields the
standard k-means. b=0 is ineffective as it is providing the same values for all centroids.

Exercise 4

We just need to split the sample mean equation to obtain the recursive expression:

                        x =                               x + xˆ = ( ni − 1) m i + xˆ                ni m i =              
                                     xDi      xDi ˆ\x
                                ni m i − xˆ    ( ni − 1) m i + m i − x                                                                ˆ      xˆ − m i         m i =       =              = m i −                               ( ni − 1)           ( ni − 1)           ni − 1

We can proceed likewise the centroid of the cluster acquiring a sample.



                                                                      5

## Page 6

Exercise 5

    1) and 2). Use the trick of exercise 4 to obtain the desired result.
    3) By comparing the equations obtained in 1) and 2) it is clear that moving a samples
      from cluster i to cluster j is advantageous if the following inequality holds:

                                            ni             2     n j             2
                                           ni −1                            xˆ − m i   n j +1 xˆ − m j

Exercise 6

1) First iteration. We compute the Euclidean distance from each point to the two
centroids.

Distances and assignments
Point A = (1, 1)
    •  To (1): 0
    •  To ( 2): 7.21
Assignment: Cluster 1

Point B = (1.5, 2)
    •  To ( 1): 1.12
    •  To ( 2): 6.10
Assignment: Cluster 1

Point C = (3, 4)
    •  To ( 1): 3.61
    •  To ( 2): 3.61
Tie case. Assign to Cluster 1 (arbitrary tie-breaking rule).

Point D = (5, 7)
    •  To ( 1): 7.21
    •  To ( 2): 0
Assignment: Cluster 2

Point E = (3.5, 5)
    •  To ( 1): 4.72
    •  To ( 2)=2.5
Assignment: Cluster 2

Point F = (4.5, 5)
    •  To ( 1): 5.32
    •  To ( 2): 2.06
Assignment: Cluster 2

Point G = (3.5, 4.5)
    •  To ( 1): 4.30
    •  To ( 2): 2.92
Assignment: Cluster 2


                                                                      6

## Page 7

Cluster assignments after iteration 1
    •   Cluster 1: A, B, C
    •   Cluster 2: D, E, F, G

Updated centroids
Cluster 1 centroid:  1=(1.83, 2.33)

Cluster 2 centroid:  2=(4.125, 5.375)


2) Second iteration. We recompute assignments using:

 1=(1.83,2.33),  2=(4.125,5.375)

After recomputing the distances:
    •  A → Cluster 1
    •  B → Cluster 1
    •  C → Cluster 1
    •  D → Cluster 2
    •  E → Cluster 2
    •  F → Cluster 2
    •  G → Cluster 2
Assignments do not change. Therefore, the algorithm has converged.

3) K-means minimizes the within-cluster sum of squared distances:


                                      c                                                                      2         1
                                                       x                 J e =                         J i       J i =                                    x −  i       i =                                                            i =1                    xDi                ni xDi

4) Possible answers:
    1. The number of clusters (K) must be chosen beforehand.
    2.  Sensitive to initialization.
    3.  Sensitive to outliers.
    4. Assumes approximately spherical clusters.
    5. Can converge to local minima.





                                                                      7
