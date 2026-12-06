# T2_DecisionTheory_ejercicios.pdf

## Page 1

Exercises MLEARN


Chapter 2. Decision theory





                                  February 2026

## Page 2

Exercise 1
Prove that the MAP criterion ˆ i = max Pr (i x ) minimizes the probability of error.
                       i

Exercise 2
Propose values for ij in minimum risk classifiers for the following tasks:
    •   Biometric data bases. Should I equally penalize the healthy/sick error and the
       sick/healthy error?
    •  SPAM. Should I equally penalize errors in the classification of an email?
    •  OCR. Should I equally penalize errors in a vowel and a consonant?


Exercise 3
Obtain the probability density function (pdf) of the random vector y = U T x    k , where
                                                                                         T U = I k ;   k  dx    d  x : N (0; C x ) C x = UΛU T    and   U = ( v1 , v 2 ,.., v k ) ;  U
 Λ = diag (1 ,  2 ,..., k ) . Interpret the result.


Exercise 4
In a two-class classification problem all classes are Gaussian with the same covariance
matrix x  N (  i , C )    i = 1,2 .
    1) Prove that a hyperplane w T ( x − x 0 ) = 0 with parameters:
        w = C −1 ( μ i − μ j )
               1                  1                       Pr (i )                                                          ln           x 0 =                         ( μ i + μ j ) −            T                                              μ i − μ j )                                                       −1                                                                      (                                                                                           Pr (j ) )(               2                                       ( μ i − μ j ) C  ( μ i − μ j )

         is the boundary of the decision regions associated to classes i and j when applying
       the MAP criterion.
    2) Obtain w and x0 for the minimum Bayesian risk criterion.
    3) Check that for more than two classes the decision boundary is no longer a
       hyperplane.


Exercise 5
                                                 d1
Assume binary-valued vectors x  0,1    in a two-classes task 1 and 2 (c = 2) with
statistically independent components:
                                                                                                    d
                                                                                                                                                                                                                                                                                                           i                                                                                                                                                                                                                                                                       i                                                            pix                                                                                               (1 − pi )1− x     x1                                          p ( x | 1 ) =                       xi = 1| 1 ) = 1 − Pr ( xi = 0 | 1 )                                           i =1             pi = Pr (x =    :                                                                                              d
                                                                                                                     1− xi                      xi = 1| 2 ) = 1 − Pr ( xi = 0 | 2 )                                  xi             qi = Pr (                                                            qi  (1 − qi )     xd                                          p (                                                  x | 2 ) = 
                                                                                                                                                                                  i =1

   1) Prove that the discriminant function when applying MAP criterion is
                         h ( x ) = ln g ( x ) = w T x + w0
     What are the expressions for w and w0?


                                                                      2

## Page 3

1Assume now that d is odd and pi = 1 − qi = p ,    i = 1,..., d Pr (1 ) = Pr (2 ) =                                                                                                           2
                                                                                                      d   1 d
   2) Prove that the decision that minimizes the probability of error is    xi           .                                                      =i 1  2  2
   3) Prove  that  the minimum  probability  of  error  is given by  the expression
                                       ( d −1) 2  d    k          d − k                       p (1 − p )     Pe ( d , p ) =                                        k = 0   k 


Exercise 6
                                                                                                  d1
In a two-categories classification task (c = 2) let us assume vectors x − 1,0,1   with
statistically independent components:

           x1                  a1i = Pr ( xi = 1 1 )  b1i = Pr ( xi = 0 1 )  c1i = Pr ( xi = −1 1 )                  x =    :    ,                               a2 i = Pr ( xi = 1 2 )  b2 i = Pr ( xi = 0 2 )  c2 i = Pr ( xi = −1 2 )           xd 

    1) Prove that the discriminant function when applying MAP is of the form:

                 hk ( x ) = ln g k ( x ) = x T A k x + w Tk x + wk    k = 1,2

        Identify the values of the matrix Ak, the vector wk and the scalar wk.
    2) What is the shape of the decision boundary?
    3) Write a code for d = 2, that plots the decision regions as a function of the input
       parameters: a1i , b1i , c1i , a2 i , b2 i , c2 i ,Pr (1 ) ,Pr (2 ) . Remember that a1i + b1i + c1i = 1 ,
      a2 i + b2 i + c2 i = 1 , Pr (1 ) + Pr (2 ) = 1 .

Hint: The probability of a vector x of independent components belonging to class j is
                                                    d
                                                                               1                                                                               2 xi ( xi +1)  − ( xi −1)( xi +1)   12 xi ( xi −1)                                a ji    b ji       c ji                      Pr ( x | j ) =
                                                                                            i =1
where exponents are chosen to be polinomials that are zero at the two values of xi that do
not correspond to the associated base, and are one for the value associated to the base.


Exercise 7
A data base is conformed by vectors z of 2 dimensions (d = 2) beloning to two Gaussian
classes (c = 2). Solve the following cases, assuming equal prior probabilites everywhere.

    1) The two classes are distributed as follows:
                                          x1     2  1  0  
                            z 1 : N      ,        
                                          y1      0  1  
                                           x2     2  1  0                              z                                                     : N      ,                                                        2
                                           y 2      0  1  
Prove that the decision boundary for an MAP classifier  is a line and compute  its
parameters as a function of x1 , y1 , x2 , y 2 ,2

                                                                      3

## Page 4

2) The two classes are distributed as follows:
                                          x1     2  1                             z                                                   : N      ,                                                        1
                                          y1        1  
                                          x2     2  1                             z                                                    : N      ,                                                        2
                                          y 2        1  
Prove that the decision boundary for an MAP classifier  is a line and compute  its
parameters as a function of x1 , y1 , x2 , y 2 ,2

    3) The two classes are distributed as follows:
                                         x1     2  1 1                            z                                                  : N      ,                                                        1
                                         y1      1  1  
                                         x2     2  1 2                            z                                                  : N      ,                                                        2
                                         y 2      2   1  
Compute the decision boundary for an MAP classifier as a function of the parameters
x1 , y1 , x2 , y 2 ,2 , 1 ,   2

    4) Assume now that the two classes are distributed as follows:
                                          x1      2  1  0                             z                                                   : N      ,1                                                       1
                                          y1       0  1  
                                          x2      2  1  0                             z                                                    : N      ,2                                                       2
                                          y 2       0  1  
Compute the decision boundary for an MAP classifier as a function of the parameters
x1 , y1 , x2 , y 2 ,12 ,2 2


Exercise 8
Assume you are given a set of N independently obtained feature vectors xi, i = 1,…, N.
The d components of each vector are binary {0,1} with probabilities (1 - pk) and pk
respectively for k = 1,…, d. The d features are mutually independent. Under these
assumptions, the density function of one observed vector x is:
                                                         d

                                                                                                                           k                                            f x ( x; p ) =    pk x                                                                                                     k (1 − pk )1− x           
                                                               k =1
                     p =  p1 ,..., pd 

    1.  Obtain the maximum likelihood estimation of the probabilities pk.
    2.  Define the decision boundary for a two class problem where  class 1  is
       characterized by the vector of probabilities p and class 2 is characterized by
       vector q, for the MAP criterion.





                                                                      4

## Page 5

Exercise 9
Consider a classification model for K classes defined by prior class probabilities
Pr(k) = πk and general class-conditional densities p(|k), where is the input feature
vector. Suppose we are given a training data set {n, tn} where n = 1, ..., N, and tn is a
binary target vector of length K that uses the 1-of-K coding scheme, so that  it has
components tnj = 1jk if pattern n is from class k and zero otherwise. Assuming that the
data points are drawn independently from this model, show that the maximum-likelihood
solution for the prior probabilities is given by:

                                       πk = Nk/N

where Nk is the number of data points assigned to class k.


Exercise 10
Determine    the    sensitivity   and    specificity    of    the  HIV    test   from
http://en.wikipedia.org/wiki/HIV_test. Using these values:
    1.  Evaluate the probability of being sick of AIDS if the result of the test is positive:
        Pr(sick|+). To that end, assume three different values for the a priori probability
       of suffering of AIDS:
            -  The fraction of the Spanish population suffering AIDS (get  it from the
              Internet).
            -  The fraction of Spanish prison population suffering AIDS.
            -  The fraction of Spanish sex workers suffering AIDS.
    2. Compute the probability of not suffering AIDS if the result of the test is negative
       Pr(healthy|‒) in the same cases.

    3. Comment the results and explain these differences.
    4.  Evaluate the probability of being sick after a second independent test with another
        positive result: Pr(sick|+,+)


Exercise 11
I have two urns. Urn #1 has three balls labelled 1, 2, and 3. Urn #2 has four balls labelled
2, 3, 4, 5. The probability of picking Urn #1 is 1/5, while the probability of picking Urn
#2 is 4/5. Assume the urns are hidden; you can’t see them, but you can see the ball I pull
from them — say, the ball labelled 3.
What’s the probability this ball came from Urn #2?


Exercise 12

My two friends, who shall remain nameless, but whom I shall refer to as P and Q, both
told me this afternoon that there is a body in my fridge. I’m not sure what to make of this,
because P tells the truth with a probability of only p, while Q (independently) tells the
truth with probability q. I haven’t looked in the fridge for some time, so if you had asked



                                                                      5

## Page 6

me this morning, I would have said that there was just as likely to be a body in it as not.
Clearly, in view of what P and Q told me, I must revise this estimate.

    a)  Explain carefully why my new estimate of the probability of there being a body
        in the fridge (hypothesis H given that both friends say there is a body, S) should
      be

                                       pq                    P ( H | S ) =                            .
                                  1 − p − q + 2 pq

I have now been to look in the fridge, and there is indeed a body in it; perhaps more than
one. It seems to me that only my enemy A, or my enemy B, or (with a bit of luck) both A
and B could be in my fridge, and this morning  I would have judged these three
possibilities to be equally likely. But tonight I asked P and Q separately whether or not A
was in the fridge, and they each said that he was (SA).

    b) What should be my new estimate of the probability that both A and B are in my
       fridge?

Of course, I tell the truth always.


Exercise 13

We are going to design the parameters of a pulsed radar, in which we want to determine
if a known signal s is present in a vector x of N samples, when it is received in a noisy
environment. To do this, we will formulate two hypotheses:
                                                                       2 I )                                                   0 : x       ( 0,
                                                                      2 I )                                                  1 : x       ( s ,
where s is the transmitted signal whose energy is N, sHs = N and 2 is the power of the
noise. Answer the following questions:
1.     Explain why it is preferable to approach the problem from the Neyman-Pearson
       point of view rather than Bayesian risk minimization.
2.     Get the Neyman-Pearson detector.
3.     Find the expression of the probability of false alarm PFA and probability of
       detection PD. How would you design the waveform s?
4.     Determine how many samples N would be needed to obtain PFA = 10-4 and
      PD = 0.99 if the desired signal-to-noise ratio is

                                                      s T s
                       SNR (dB) = 10 log      2 = -30 dB.                         N
       Provide the result in terms of the function Q(.):

                                                    1        x 2 
                                                     dx                   Q () =        exp  −                                     2      2 




                                                                      6

## Page 7

Solutions

Exercise 1

The proof is in corollary of the slides of chapter 2.

Exercise 2

According to your criterion, decide if 12 should be larger than 21 depending on the
relevance of errors committed by your classifier in each case.

Exercise 3

The random variable y has uncorrelated elements and hence its covariance matrix is
diagonal.

Exercise 4

    1) The MAP decision boundary between classes 1 and 2 is obtained by equating the
        posterior probabilities, or rather, their natural logarithms:

    g1 ( x ) = g 2 ( x ), where

                                                                       1                                                                                      d                                                     1                                                                                                     1    g i ( x ) = ln p ( x i ) + ln Pr (i ) = −                                                                ( x − μ i ) −                                                     2 ( x − μ i )T C −                                                                                      2 ln ( 2) −                                                                                                     2 ln C + ln Pr (i )
   when operating it is simple to obtain the linear equation above. It is useful to take
     into consideration the following esasy-to-prove notable identity:
                              ( μ i − μ j )T C −1 ( μ i + μ j ) = μ Ti C −1μ i − μ Tj C −1μ j
    2) For the MBR criterion, the decision boundary is obtained after equating the
       conditional risks:
            C (1 x ) = C (2 x )
        11 Pr (1 x ) + 12 Pr (2 x ) = 21 Pr (1 x ) + 22 Pr (2 x )
                  Pr (1 x )  12 − 22                       =                 , and by taking logarithms...
                  Pr (2 x )  21 − 11
                12 − 22                g1 ( x ) = g 2 ( x ) + ln
                21 − 11
         If comparing this equation with the definition of ig ( x ) , it can be readily seen that
       the presence of the costs is equivalent to a modification of the prior probabilities.
       Therefore, in the parameters of the MBR classifier only x0 is modified.
    3) For the three classes problem, the decision boundary between classes 1 and 2 is
       given by:
         C (1 x ) = C (2 x )
                  (11 − 21 ) Pr (1 x ) + (12 − 22 ) Pr (2 x ) + (13 − 23 ) Pr (3 x ) = 0
      which it is not possible to simplify by extracting logarithms, and the decision
      boundary is obtained from a sum of exponential functions.





                                                                      7

## Page 8

Exercise 5

    1.
      P r (1 | x ) = Pr (2 | x )
      p ( x | 1 ) Pr (1 ) = p ( x | 2 ) Pr (2 )
        ln p ( x | 1 ) + ln Pr (1 ) = ln p ( x | 2 ) + ln Pr (2 )

            d                d                                             d               d
                                                       1 − xi ) ln (1 − qi ) + ln P r (2 )             xi ln pi +  (                   1 − xi ) ln (1 − pi ) + ln Pr (1 ) =                                                    xi ln qi +  (
                    i =1                         i =1                                                                              i =1                        i =1

            d                                    d                pi      (1 − pi )          (1 − pi )    P r (1 )                        +                                       ln      + ln      = 0               ln   − ln                   xi                                                                                                                                                      i =1    (1 − qi )     Pr (2 )                    i =1     qi       (                    1 − qi ) 
     From where it is straightforward to derive the expressions for w and w0.

    2. The decision bounday is obtained using the MAP criterion (it is the one minimizing
       the probability of error) and it is obtained from Pr (1 x ) = Pr (2 x )  . By using
                                                                                                        d   1 d
       the values proposed in the result of section 1, the decision rule    xi         is                                                       =i 1  2  2
       obtained.

    3. The probability of error is obtained from the expression:

     P ( e ) = Pr(decide 2 when 1 happens) + Pr(decide 1 when 2 happens) =
         = Pr(2 |  1 )Pr(1 ) + Pr(1 |  2 )Pr(2 )
                                                                         d     d
      which implies computing the probability of                                                  xi    when the vector x belongs                                                                                                                                                     i =1    2
                                                             d     d
        to class 2, and the probability of                                         xi    when the vector x belongs to class                                                                                                                            i =1    2
      1. The expressions involve a combinatorial number that is the same in both cases.
      Use equal prior probabilities.



Exercise 6
                       1
       1) The MAP rule is Pr (1 x )  Pr (2 x ) . If applying the Bayes rule and the
                       2
          monotonicity of the logarithm, we can express it as:
                      1
            ln Pr ( x | 1 ) + ln Pr (1 )  ln Pr ( x | 2 ) + ln P r (2 ) .
                      2
        Now, let us plug the probability of the observed vector x given in the hint:


           d
                       1                             1     d      1                       2 xi ( xi +1)  − ( xi −1)( xi +1)   12 xi ( xi −1)                                                                                                         2 xi ( xi +1)  − ( xi −1)( xi +1)   12 xi ( xi −1)     ln                                           a2 i    b2 i       c2 i    + ln P r (2 )          a1i    b1i       c1i    + ln Pr (1 )  ln 
                   i =1                       2        i =1




                                                                      8

## Page 9

1        d              1          a1i                b1i    1           c1i     Pr (1 )          xi ( xi + 1) ln   − ( xi − 1)( xi + 1) ln   + 2 xi ( xi − 1) ln     + ln        0    2
                                                  2             i =1            a2 i               b2 i              c2 i     Pr (2 )

        d                                                   1          2  1   a1i    b1i    1   c1i       1   a1i    1   c1i     b1i      Pr (1 )               − ln                                            + ln                                                  + ln                                                                  0                                                                                                 2 ln                    + 2 ln                                                            2 ln                                     − 2 ln        xi                                                                   + xi                                                                                                                                                
             i =1             a2 i                    b2 i                              c2 i                                      a2 i                                                  c2 i                                                    b2 i                                                                  Pr (2 ) 2                                                                                                                                                                                                                                          

      and from here, the definition of Ak and wk are:

                      ak 1ck 1        akd ckd                    1    A k = 2 diag  ln    2         ln     2   
                       bk 1          bkd  
                  ak 1        akd             T    1    w k = 2  ln           ln    
                  ck 1         ckd 
                   d
                       ln bki + ln P r (k )     w0 = 
                                 i =1

  2) The decision boundary is a quadratic form as long as matrix A is different for
     each class. Since matrix A is diagonal, the eigenvalues can be readily observed.
     The actual shape of the decision boundary depends on their signs, and hence, on
      the relative values of a, b and c.


Exercise 7
In all cases, the decision boundary is obtained by developing the equation associated to
                     1
the MAP decision rule: Pr (1 z )  Pr (2 z ) using the Gaussian function for the density
                     2
of data. Whenever the covariance matrices are equal for both classes, the boundary is a
hyperplane. Otherwise, the boundary is a quadratic curve.


Exercise 8

  1. The ML criterion is defined as the maximum of the loglikelihood of our data.
     Since vectors x have been obtained independently:
                                   N                        N   d
                                                                                                                                                                                                                                                                         i , k                                                                                                                                                                                                                                 i , k                               ln                                                         ln            pˆ k , ML = arg max                                                    f ( x i ; p ) = arg max                                                   pkx                                                                                   (1 − pk )1− x                                                              p                                                                p
                                                                                  i =1                                                        i =1  k =1
                                             1  N
                                                       xi , k    By developing the expression, we obtain: pˆ k , ML =                                  N   i =1
  2. The decision boundary is obtained by equating:
                                 Pr (1 x ) = Pr (2 x )
                                             f x ( x; p ) Pr (1 ) =  f x ( x; q ) Pr (2 )
      resulting in a hyperplane whose parameters are related to vectors p and q as well as
      the prior probabilities





                                                                      9

## Page 10

Exercise 9





Exercise 10

Follow the lines described in the slides of chapter 2 dedicated to this example.


Exercise 11

Applying the Bayes rule we obtain:

                                                     1 4
                                                                                                                                         Pr ( ball=3 urn #2 ) Pr ( urn #2 )     4 5     3         Pr ( urn #2 ball=3 ) =                      =         =                                    Pr ( ball=3 )          1 4  1 1  4                                                                                                          +    
                                                   4 5  3 5

Exercise 12

b) Applying the Bayes rule carefully, the probability that both bodies are in the fridge is:



                                                                     10

## Page 11

P ( S A | A and B ) P ( A and B )  P ( A and B | S A ) =                      P ( S A )
               P ( S A | A and B ) P ( A and B )                     pq  =                                                =
   P ( S A | A and B ) P ( A and B ) + P ( S A | B ) P ( B ) + P ( S A | A ) P ( A )  1 − p − q + pq



Exercise 13

1.  When a priori probabilities are not available, it is necessary to use the Neyman-
    Pearson criterion to build a decision rule.

2.

                           ( x − s )T ( x − s ) 
                exp  −            2                                       H1                                           1                                                              f ( x |   1 )                              2                                                        =                               = exp                                                                     ( − s                                                    −                                                                           T x − x T s + s T s )                                                                               2                                         T           f ( x |   0 )              x x               2                     H 0
                     exp  −     2                                 2 

Working with the expression to leave all that depends on x on the left side:

                H 1
                T                              2     1  T       y   s x   ln  +  s s = '
                H 0         2

This expression shows that the only relevant statistics for our problem is y = s T x . The
threshold ’ has to be computed to meet a certain false alarm probability (next section).

3.    To calculate the probabilities of detection and false alarm, the statistics of y (real
        scalar) must be determined in each hypothesis:
                                                                    2 s T s )                                                0 : y        ( 0,
                                                         T s ,2 s T s )                                               1 : y        ( s

                                                                                                            1                                                  1  y 2  
                                            −                                                             dy =                                               exp                                                                                                                                                                                                                      PFA = Pr(   1 |   0 ) = Pr  y  '|   0  = '                                                  2 2 s T s                                      22 s T s                                                                                                                                        
              '   
      = Q       2 T                 s s 


                                                                                                 2                                                                   T                                         1          1 y − s s                                             exp  −                                                                           dy =  PD = Pr(   1 |   1 ) = Pr  y  '|   1  =                                                                                           2 T                                                                   2 T                             '                                                              2  s s                                     2 s s                                                                          
           '− s T s 
    =Q          
           2 s T s 




                                                                     11

## Page 12

These probabilities don't depend on the waveform s, only on its energy Ts s , so any
waveform would come in handy as long as it met the bandwidth that radar can transmit
on.

4.     Based on the previous expressions:

             ' = 2 s T s Q −1 ( PFA )


                                                                                                                                                                                                                T s         '− s T s           2 s T s Q −1 ( PFA ) − s                                                                       −1          s T s                                                                                                                            =PD = Q                    = Q                                     = Q  Q   ( PFA ) −      2                  2 T                                        2 T                                                           s s           s s                    
                                                   −1       N                                                                       −1            −1        2   = Q  Q   ( PFA ) −             N = 1000  (                              Q   ( PFA ) − Q   ( PD ) )
                   1000 





                                                                     12
