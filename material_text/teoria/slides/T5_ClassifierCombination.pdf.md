# T5_ClassifierCombination.pdf

## Page 1

[No extractable text; scanned page or image]

## Page 2

[No extractable text; scanned page or image]

## Page 3

[No extractable text; scanned page or image]

## Page 4

[No extractable text; scanned page or image]

## Page 5

F
F


‒

## Page 6

1? → F1

2? → F2

## Page 7

F2

                            D

                                    C1
                               F1

## Page 8

F(x)
c = 2
                           F1: simple model                                        F2: complex model
d = 2

h(x) = 0


                      NN with a few neurons                                    NN with many neurons

## Page 9

K (h, D)=     K ( h)+K (D using h)


• h
                                                          K(h) = ·h
•                       D            h
                                                         K(D using h) =
•                                                                            K(h, D)

## Page 10

[No extractable text; scanned page or image]

## Page 11

[No extractable text; scanned page or image]

## Page 12

[No extractable text; scanned page or image]

## Page 13

[No extractable text; scanned page or image]

## Page 14

[No extractable text; scanned page or image]

## Page 15

•

•

•

## Page 16

[No extractable text; scanned page or image]

## Page 17

Training on              =x     ,y  ,x    ,y   ,    ,x    ,y   
                               1    1    2    2         N     N

 1 initialize  K ,m

 2 for k    =1:K

 3          Draw a bootstrap sample                      by randomly sampling n vectors with replacement from
                                                      k

 4          Grow a decision tree T               on
                                               k         k

 5                 i. At each node

 6                     −Randomly select m features from the total d features

 7                     −Find the best feature and threshold among these m to split the node

 8                 ii. Recursively split the nodes until a stopping criterion is met

 9          Store the trained tree T
                                               k

10 end

                                                                                                          i
Prediction on a new vector

     Classification: return majority voting (or soft combining) among T( x),T                                           ( x),...,T    ( x)
                                                                                                              1        2             K
                                                                         K
                                                                 1
     Regression: return average prediction                                   T  ( x)
                                                                 K            k
                                                                    k=1

## Page 18




                                            −   −
          −

## Page 19

[No extractable text; scanned page or image]

## Page 20

•                                                 D
                  D1          n1

•
                        C1

•
                  D2          n2

                   C1:                                                           C1
                                            n
                                                n1

•
                        C2

•
                 D3
     n
          n1    n2              C1       C2

•


                                        n2

                             n1

## Page 21

xi

                                                                                                                                                                                                           xi




                                                                                                (1)
 1 initialize                   =x        ,y     ,x     ,y     ,      ,x      ,y      , w          =1/       N for all n
                                         1      1      2      2             N       N           n

 2 for m=1:M

                                                                                                                          (m)
 3              Train weak learner hm( x) using                                            and weights wn                        associated to each sample

                             N
                                      (m)
 4              m     =          wn       I (hm(xn)                yn)
                           
                            n=1

                            1
 5             m       =      ln     (1−m)            m
                             2      (                          )

 6              for n       =1:N

                                              (m)
                                        w          exp        −                  if  h      (x     )   =   y     (correctly classified)
                         (m+1)               n             (        m)                    m       n            n
 7                    wn           = 
                                                (m)
                                            wn        exp(m)                      if  hm(xn)               yn (incorrectly classified)
                                        

                                                            N
                         (m+1)               (m+1)                   (m+1)
 8                    w                  w                      w
                         n                   n                      n
                                                          
                                                           n=1

 9              end

                                                                                                                                                  (m)
10         end                                                                                                                                 w
                                                                                                                                                  n

                                                          M
11 return             fM   ( x)    =   sign                   lhl      ( x)
                                                 (l=1                        )

## Page 22

Video of AdaBoost in action: https://www.youtube.com/watch?v=k4G2VCuOMMg

## Page 23

[No extractable text; scanned page or image]

## Page 24

[No extractable text; scanned page or image]

## Page 25

M


                                                     Ck


              E   =1/ 2−G             for some   G           0
                k                k                       k


       M                              M                                  M
                                                                                
                                                      2                        2
E  =        2   E     1−E         =         1−4G        exp       −2       G
                   k(        k)                      k                        k
                                                                     
       k=1                           k=1                               k=1      

## Page 26

F(x)

## Page 27

F(x)

## Page 28

c


      g      =1
         kj

j=1

## Page 29

[No extractable text; scanned page or image]

## Page 30

[No extractable text; scanned page or image]

## Page 31

[No extractable text; scanned page or image]

## Page 32

[No extractable text; scanned page or image]

## Page 33

[No extractable text; scanned page or image]

## Page 34

[No extractable text; scanned page or image]

## Page 35

p

k             N


                                                                            pˆ      =k/N
                                                                               ML



           N

                                     




                                                               

                                                                l
                                                       N (p−)
                                                                 
                                                                   N
                                               l                               k            N −k
              Pr       k /N         p−          =                        p    (1−    p)
                                                                      
          2                                                k=0         k
                                                                         
                                                                      u
                                                             N (p+    )
                                                                        
                                                                         N
                                               u                                     k             N −k
              Pr       k /N         p+           = 1−                           p   (1−     p)
                                                                             
          2                                                      k=0         k
                                                                                

## Page 36



## Page 37

Left problem                                                                             Right problem

https://en.wikipedia.org/wiki/McNemar%27s_test

## Page 38

[No extractable text; scanned page or image]

## Page 39

        1           for nd    +1
          
                  d
f ( n,  d)=  1       n−1
          
                               for n  d  +1
            n−1          
                 
            2           i
                i=0      






        

      ≈

## Page 40

[No extractable text; scanned page or image]

## Page 41

−

         

## Page 42




f(x|0)
f(x|1)
f(x|0)Pr(0)
f(x|1)Pr(1)
Samples from 0
Samples from 1

## Page 43

c
                                minimize               t     logz     ( x)
                                                          k k         k
                                                −
                                       w
                                                   k=1





                           
                                                                                          

## Page 44

x’

                                                                                                 is a random value in (0,1)
                                                                      x’= xi + (1-)xj
                                                      xi
                                           xj



Imbalanced Classification | Handling Imbalanced Data using Python
(analyticsvidhya.com)

## Page 45

[No extractable text; scanned page or image]

## Page 46

[No extractable text; scanned page or image]

## Page 47

[No extractable text; scanned page or image]

## Page 48

https://www.youtube.com/watch?v=eRUEVYndh9c

https://www.ajl.org/

## Page 49

[No extractable text; scanned page or image]

## Page 50

Why this decision?
                         Why not something else?
                         When do you succeed?
                         When do you fail?
                         When can I trust you?
                         How do I correct an error?


                                                   •  Saliency Maps
Output                                             •  Integrated Gradients
prediction                                         •  Activation Maximization
                                                   •  Occlusion Sensitivity
    yi                                             •  Class Activation Mapping
                                                   •  LIME

## Page 51

[No extractable text; scanned page or image]

## Page 52

[No extractable text; scanned page or image]

## Page 53

[No extractable text; scanned page or image]

## Page 54

[No extractable text; scanned page or image]

## Page 55

[No extractable text; scanned page or image]

## Page 56

[No extractable text; scanned page or image]

## Page 57

[No extractable text; scanned page or image]

## Page 58

[No extractable text; scanned page or image]

## Page 59

[No extractable text; scanned page or image]

## Page 60

[No extractable text; scanned page or image]
