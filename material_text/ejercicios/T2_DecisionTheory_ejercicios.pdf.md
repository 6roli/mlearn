# T2_DecisionTheory_ejercicios.pdf

## Page 1

Exercises MLEARN


Chapter 2. Decision theory













                                                                                                February 2026

## Page 2

Exercise 1
Prove that the MAP criterion


Exercise 2
Propose values for ij in minimum risk classifiers for the following tasks:
     •     Biometric data bases. Should I equally penalize the healthy/sick error and the
           sick/healthy error?
     •     SPAM. Should I equally penalize errors in the classification of an email?
     •     OCR. Should I equally penalize errors in a vowel and a consonant?


Exercise 3
Obtain the probability density function (pdf) of the random vector y = U x                                                       , where
                                                                                                                  T
                                                                 and          U   =(v1 ,v2,..,vk);    U U = Ik;    k                     d

                                     . Interpret the result.



Exercise 4
In a two-class classification problem all classes are Gaussian with the same covariance
matrix                                          .

     1)    Prove that a hyperplane                                          with parameters:





           is the boundary of the decision regions associated to classes i and j when applying
           the MAP criterion.
     2)    Obtain w and x0 for the minimum Bayesian risk criterion.
     3)    Check that for more than two classes the decision boundary is no longer a
           hyperplane.


Exercise 5

Assume binary-valued vectors                                          in a two-classes task 1 and 2 (c = 2) with

statistically independent components:
                                                                                                                  d
                                                                                                                         x             1−xi
                                                                                                                          i
        x1                                                                                   p   x|       =        p     1−    p
                                                                                                 (        1)           i  (        i)
                                                                                                               i=1
x        :
   =                                                                                                             d
                                                                                                                         x            1−xi
                                                                                                                        i
        xd                                                                                     p(x    |2   )=        qi   (1−    qi)
                                                                                                               
                                                                                                                  i=1

     1)    Prove that the discriminant function when applying MAP criterion is
                                                                               T
                                                  h( x)=ln g( x)=w x+w0

           What are the expressions for w and w0?


                                                                                                                                           2

## Page 3

Assume now that d is odd and

     2)    Prove that the decision that minimizes the probability of error is                                                          .

     3)    Prove       that     the    minimum           probability         of    error     is    given      by     the    expression





Exercise 6

In a two-categories classification task (c = 2) let us assume vectors                                                                 with

statistically independent components:


                        ,



     1)    Prove that the discriminant function when applying MAP is of the form:



             Identify the values of the matrix Ak, the vector wk and the scalar wk.
     2)    What is the shape of the decision boundary?
     3)    Write a code for d = 2, that plots the decision regions as a function of the input
           parameters:a1i,b1 i,c1i,a2i,b2i,c2i,Pr(1),Pr(2                           ). Remember that



Hint: The probability of a vector x of independent components belonging to class j is



where exponents are chosen to be polinomials that are zero at the two values of xi that do
not correspond to the associated base, and are one for the value associated to the base.


Exercise 7
A data base is conformed by vectors z of 2 dimensions (d = 2) beloning to two Gaussian
classes (c = 2). Solve the following cases, assuming equal prior probabilites everywhere.

     1)    The two classes are distributed as follows:
                                                             x1           1      0
                                                                           2
                                                 z1:N                ,                
                                                                                    
                                                                  y1           0     1
                                                                                   

                                                              x2           1      0
                                                                            2
                                                 z      :N            ,                
                                                      2                              
                                                                  y2            0     1
                                                                                    
Prove that the decision boundary                          for an MAP             classifier       is a line and compute its
                                                                   2
parameters as a function of x1 ,y1 ,x2,y 2,

                                                                                                                                           3

## Page 4

2)    The two classes are distributed as follows:





Prove that the decision boundary                        for an MAP             classifier      is a line and compute its
parameters as a function of

     3)    The two classes are distributed as follows:





Compute the decision boundary for an MAP classifier as a function of the parameters


     4)    Assume now that the two classes are distributed as follows:
                                                           x1          21      0
                                               z:N                 ,1               
                                                    1                             
                                                                y1           0     1
                                                                                 

                                                            x2            1     0
                                                                           2
                                               z     :N             ,2               
                                                    2                               
                                                                y2             0    1
                                                                                   
Compute the decision boundary for an MAP classifier as a function of the parameters




Exercise 8
Assume you are given a set of N independently obtained feature vectors xi, i = 1,…, N.
The d components of each vector are binary {0,1} with probabilities (1 - pk) and pk
respectively for k = 1,…, d. The d features are mutually independent. Under these
assumptions, the density function of one observed vector x is:
                                                                d
                                                                        xk           1−xk
                                               f  ( ; )=            pk    (1−    pk)
                                                x x p
                                                              
                                                               k=1
                                              p=p1,...,pd

     1.    Obtain the maximum likelihood estimation of the probabilities pk.
     2.    Define       the    decision       boundary         for    a   two     class     problem        where       class    1     is
           characterized by the vector of probabilities p and class 2 is characterized by
           vector q, for the MAP criterion.




                                                                                                                                       4

## Page 5

Exercise 9
Consider      a classification      model      for   K   classes    defined     by   prior   class    probabilities
Pr(k) = πk and general class-conditional densities p( |k), where is the input feature
vector. Suppose we are given a training data set {n, tn} where n = 1, ..., N, and tn is a
binary target vector of length K that uses the 1-of-K coding scheme, so that it has
components tnj = 1jk if pattern n is from class k and zero otherwise. Assuming that the
data points are drawn independently from this model, show that the maximum-likelihood
solution for the prior probabilities is given by:

                                                     πk = Nk/N

where Nk is the number of data points assigned to class k.



Exercise 10
Determine          the      sensitivity       and       specificity        of      the      HIV       test      from
http://en.wikipedia.org/wiki/HIV_test. Using these values:
     1.   Evaluate the probability of being sick of AIDS if the result of the test is positive:
          Pr(sick|+). To that end, assume three different values for the a priori probability
          of suffering of AIDS:
            -    The fraction of the Spanish population suffering AIDS (get it from the
                 Internet).
            -    The fraction of Spanish prison population suffering AIDS.
            -    The fraction of Spanish sex workers suffering AIDS.
     2.   Compute the probability of not suffering AIDS if the result of the test is negative
          Pr(healthy|‒) in the same cases.
     3.   Comment the results and explain these differences.
     4.   Evaluate the probability of being sick after a second independent test with another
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

     a)    Explain carefully why my new estimate of the probability of there being a body
           in the fridge (hypothesis H given that both friends say there is a body, S) should
           be

                                                                             pq
                                                 P (H |    S)                               .
                                                                = 1−p−q+2pq

I have now been to look in the fridge, and there is indeed a body in it; perhaps more than
one. It seems to me that only my enemy A, or my enemy B, or (with a bit of luck) both A
and    B    could      be    in   my     fridge,      and    this    morning         I would        have      judged       these     three
possibilities to be equally likely. But tonight I asked P and Q separately whether or not A
was in the fridge, and they each said that he was (SA).

     b)    What should be my new estimate of the probability that both A and B are in my
           fridge?

Of course, I tell the truth always.


Exercise 13

We are going to design the parameters of a pulsed radar, in which we want to determine
if a known signal s is present in a vector x of N samples, when it is received in a noisy
environment. To do this, we will formulate two hypotheses:



where s is the transmitted signal whose energy is N, sHs = N and 2 is the power of the
noise. Answer the following questions:

1.         Explain why it is preferable to approach the problem from the Neyman-Pearson
           point of view rather than Bayesian risk minimization.

2.         Get the Neyman-Pearson detector.

3.         Find the expression of the probability of false alarm PFA and probability of
           detection PD. How would you design the waveform s?

4.
           Determine          how      many       samples       N    would       be   needed       to   obtain      PFA    =   10-4     and
            PD = 0.99 if the desired signal-to-noise ratio is
                                                                                        T
                                                      SNR (dB) = 10 log               s s2 = -30 dB.
                                                                                     N

           Provide the result in terms of the function Q(.):
                                                                                           2
                                                                          1              x   
                                                      Q()=                    exp     −       dx
                                                                                             
                                                                       2                2
                                                                                             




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
    1)   The MAP decision boundary between classes 1 and 2 is obtained by equating the
         posterior probabilities, or rather, their natural logarithms:


     when operating it is simple to obtain the linear equation above. It is useful to take
     into consideration the following esasy-to-prove notable identity:

    2)   For the MBR criterion, the decision boundary is obtained after equating the
         conditional risks:





         If comparing this equation with the definition of
         the presence of the costs is equivalent to a modification of the prior probabilities.
         Therefore, in the parameters of the MBR classifier only x0 is modified.
    3)   For the three classes problem, the decision boundary between classes 1 and 2 is
         given by:


         which it is not possible to simplify by extracting logarithms, and the decision
         boundary is obtained from a sum of exponential functions.



                                                                                                        7

## Page 8

Exercise 5
      1.







             From where it is straightforward to derive the expressions for w and w0.

       2.  The decision bounday is obtained using the MAP criterion (it is the one minimizing
             the probability of error) and it is obtained from
                                                                                                                                              d         1
                                                                                                                                                              d
             the values proposed in the result of section 1, the decision rule                                                                     xi               is
                                                                                                                                             
                                                                                                                                             i=1        2     2
             obtained.
       3.     The probability of error is obtained from the expression:




              which implies computing the probability of                                                              when the vector x belongs

              to class 2, and the probability of                                                    when the vector x belongs to class

             1. The expressions involve a combinatorial number that is the same in both cases.
              Use equal prior probabilities.


Exercise 6
                                                                     1
              1)     The MAP rule is Pr(1                      x)       Pr(2        x ). If applying the Bayes rule and the
                                                                     2
                     monotonicity of the logarithm, we can express it as:
                                                                  1
                     lnPr(x|)+lnPr()                                lnPr(x|)+lnPr().
                                        1                     1                          2                     2
                                                                  2
                     Now, let us plug the probability of the observed vector x given in the hint:

               d                                                                       1        d
                      1                               1                                                 1                               1
                      2xi (xi+1)   −(xi−1)(xi+1)      2xi (xi−1)                                        2xi (xi+1)   −(xi−1)(xi+1)      2xi (xi−1)
         ln        a1i           b1i               c1i           +   ln Pr(1)             ln        a2i           b2i               c2i            +  ln  Pr(2       )
                                                                                              
              i=1                                                                      2       i=1



                                                                                                                                                                     8

## Page 9

d                                                                                                     1
                              a                             b                        c          Pr(1)
            1                   1i                            1i    1                   1i
            2xi  (xi  +1) ln       −(xi   −1)(xi    +1) ln       +  2xi  (xi−1) ln          +  ln               0
                                                                                        
       i=1                     a2i                           b2i                      c2i         Pr(2    )2
                                                                                         

       d                                                                                                        1
                     a          b           c                a            c          b           Pr(1)
              2   1      1i        1i    1     1i           1      1i   1      1i          1i
          xi     2ln       −ln       +  2ln        +  xi   2ln       −2  ln        +ln       +ln                0
                                                                              
                                                                                             
       i=1             a2i       b2i          c2i                a2i          c2i         b2i         Pr(2    )2
                                                                                         

          and from here, the definition of Ak and wk are:

                               a c                  a c     
                  1               k1k1                kd  kd
          Ak   =    diag    ln                   ln
                  2                2                   2    
                                  bk1                 bkd
                                                            

             T          a                a    
                  1        k1               kd
          wk   =      ln               ln
                  2                           
                         ck1              ckd
                                              
                   d
          w0   =     lnbki  +  ln Pr(k    )
                 
                  i=1

  2)    The decision boundary is a quadratic form as long as matrix A is different for
        each class. Since matrix A is diagonal, the eigenvalues can be readily observed.
        The actual shape of the decision boundary depends on their signs, and hence, on
        the relative values of a, b and c.


Exercise 7

In all cases, the decision boundary is obtained by developing the equation associated to

the MAP decision rule:

of data. Whenever the covariance matrices are equal for both classes, the boundary is a
hyperplane. Otherwise, the boundary is a quadratic curve.



Exercise 8

  1.    The ML criterion is defined as the maximum of the loglikelihood of our data.
        Since vectors x have been obtained independently:



                                                                                  N
                                                                              1
        By developing the expression, we obtain:                   pˆk ,ML=          xi ,k
                                                                                 
                                                                              N   i=1

  2.    The decision boundary is obtained by equating:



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
                                                                                                             
                                                 Pr ball=3 urn #2 Pr (urn #2)                                             3
                                                     (                      )                             4 5
                Pr urn #2 ball=3             =                                                   =                     =
                    (                      )
                                                                Pr ball=3                            1 4       1 1        4
                                                                    (           )
                                                                                                           +     
                                                                                                     4 5       3 5
Exercise 12
b) Applying the Bayes rule carefully, the probability that both bodies are in the fridge is:

                                                                                                                                         10

## Page 11

Exercise 13

1.    When a priori probabilities are not available, it is necessary to use the Neyman-
      Pearson criterion to build a decision rule.

2.





Working with the expression to leave all that depends on x on the left side:



                                                                                                                         T
This expression shows that the only relevant statistics for our problem is                                        y = s x . The
threshold ’ has to be computed to meet a certain false alarm probability (next section).

3.         To calculate the probabilities of detection and false alarm, the statistics of y (real
           scalar) must be determined in each hypothesis:



                                                                                                                2
                                                                                                                   
                                                                                 1                     1      y
       PFA   =  Pr(      1|     0)  =  Pry      '|        0  =                          exp−                    dy    =
                                                                                                              2  T
                                                                                    2  T                            
                                                                     '                               2      s s
                                                                             2s s
                                                                                                                    
                          '       
             = Q
                           2  T    
                        s s

                                                                                                                   2
                                                                                                              T
                                                                                                                     
                                                                             1                     1    y−s s
     P    =  Pr(        |     )=    Pr    y  '|            =                          exp−                         dy    =
       D             1      1                           1                                                 2  T
                                                                                2  T
                                                                 '                               2       s s      
                                                                         2s s
                                                                                                                     
                           T
                '−s s        
          =Q
                              
                        2  T
                   s s




                                                                                                                                  11

## Page 12

These probabilities don't depend on the waveform s, only on its energy
waveform would come in handy as long as it met the bandwidth that radar can transmit
on.
4.         Based on the previous expressions:











                                                                                                                                         12
