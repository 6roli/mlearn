# T2_DecisionTheory_apuntes.pdf

## Page 1

[No extractable text; scanned page or image]

## Page 2

[No extractable text; scanned page or image]

## Page 3

D   =      x  ,y    ,  x   ,y     ,    ,  x   ,y
          (   1    1) (    2    2)        (   N     N)
                                       d
   feature vectors  x           
                               i
   labels or classes  y                           =   ,,           ,
                                i                        1    2          c
yˆ=h     ( x)
       





                    |     | 2

## Page 4

[No extractable text; scanned page or image]

## Page 5

[No extractable text; scanned page or image]

## Page 6

Pr(),...,Pr()
             1                            c







                       c
f       x                                  x             Pr       
  x  ( )                                             j           (       j)
               =            f x       (               )
                                      j
                     i=1

## Page 7

LIKELIHOODPRIOR
POSTERIOR=
              EVIDENCE

## Page 8

Pr  

   (  j)

## Page 9

Observations
                                        x
                                                     Model of nature
State of nature
                                                         fx(x/j)



                                                        A prioris

## Page 10

[No extractable text; scanned page or image]

## Page 11

[No extractable text; scanned page or image]

## Page 12

[No extractable text; scanned page or image]

## Page 13

x                                          =     arg max Pr                                   x
                                                                      MAP                                               (       i        )
                                                                                                      
                                                                                                         i




x

## Page 14

1
                                                                                                                                         Pr        x                            Pr                  x
                                                                                                                                                 (      1        )                       (       2        )
                                                                                                                                                                       
                                                                                                                                                                           2



R2                    R1                  R2                        R1

## Page 15

=              arg max Pr                                          x         =      arg max Pr                                             f          x     
                                                                           (        i         )                                                 (        i  )        x    (               i  )
                                                     i                                                                    i


                                                                      x0



Pr()                  =      Pr()                                            =             arg max Pr                                        x         =     arg max                       f        x     
               1                              2                                                                                     (        i         )                                             (               i  )
                                                                                                                                                                                  
                                                                                                                   i                                                                  i

## Page 16

[No extractable text; scanned page or image]

## Page 17

P ( e)=Pr( happens and  is decided)+Pr( happens and  is decided)=
                                1                                              2                                                      2                                             1

              =    Pr(|)Pr()+Pr(|)Pr()
                                 2       1                  1                       1        2                   2

                                                                                                 c       c

                                                                          P ( e)                               Pr(|)Pr()
                                                                                                                            i        j                  j
                                                                                        = 
                                                                                               i=1      j=1
                                                                                                        j i













              
                   ij                                                                                                                           
                                                                                                                                                     j


                                                                                                                                                                
                  ii                                                                                                                                                  i

## Page 18

R1,…, Rc

                                                                              x(1)

                              R2
                                                         R3
                                                                                                                                                      c
                    R1
                                                                                                  d
                                                                                              R       =     R          R     ...       R        =          R
                                                                                                               1           2               C                   i
x(0)
                                                                                                                                                     i=1
                                                                                              R     R            = 
                                                                                                  i           j


                                                            x                                                                                              
                                                                                             i

## Page 19

[No extractable text; scanned page or image]

## Page 20

[No extractable text; scanned page or image]

## Page 21

i




Bayes
theorem



                                                           Risk associated class i

                                                                
                                                                       ≠

                                                                     c                                           c
                                                                                                                                                                           
                                                     N1                                                                                                                   
                          R      =      x                                       Pr(           | x)                       Pr(           | x),          k           i
                             i                                               ij              j                           kj              j                                 
                                                                                                              
                                                                    j=1                                         j=1
                                                                                                                                                                           
                                                                                                                                                                           

## Page 22

        =  arg min      C        x
                                                                    MRB                      (   j    )
                                                                                      j


c




                                                         1
                                           Pr  x                          
                                              (   1   )             −
                                                                  12     22
                                                                              =
                                                                           
                                           Pr      x    2         −
                                              (   2   )          21     11


                                                                                                   x

## Page 23









                                                                   i=     j
                                   Pr(e) if       
                                                     ij= 
                                                                    i     j
                                                           

                   c                                                  c

                                                                                                        MBR criterion
C x          =           Pr         x    =Pr        x        +      Pr            x
   (   i    )            ij     (    j   )             (   i    )                (    j    )
                                                                    
                                                                                                        becomes MAP
                  j=1                                                 j=1
                                                                      j i

              =Pr        x        +1 −Pr            x         =−        −Pr            x
                         (    i   )                  (    i    )            (          )     (   i    )
                                          (                     )

## Page 24

Costs arranged into
                                                                  a c × c matrix

                 Pr    x
                      (   1    )
                Pr         x
ˆMAP                 (    2    )
                                                    

                                                             C x
                                                                 (   c     )

## Page 25

x
        ~
                   x
D/A
DSP
                  A/D
                                                                                          : No target
                                                                                              1
                   AI
                                                                                          : Target is present
                                                                                              2

## Page 26

P          Pr(decide                   when              )  =   Pr(         |      )   =        f        ( x|        )  dx
  D                                 2                   2                   2        2                x                2
                                                                                                          2
                                                                                                
                                                                                               R2











                                   R      =    arg max           P
                                      2                             D
                                                     R2

                                                 subject to P                 
                                                                         FA

## Page 27

f      ( x|)
                                                                                                       x              2
                                                                                                           2
                                                                                                                                                

                                                                                                      f      ( x|)
                                                                                                        x             1
                                                                                                           1



                                     P       =            f      ( x|)dx           =
                                       FA                  x             1
                                                              1
                                                  xR2

                                                            


                                                                                                                                           

(R    , )   =   P    −       P      −          =          f       ( x|)        dx−                  f      ( x|)        dx−
    1              D         (   FA          )                 x              2                           x             1
                                                                   2                                           1
                                                                                                                                         
                                                     xR2                                         xR2
                                                                                                                                           


             =            f       ( x|)−              f      ( x|)          dx+
                            x             2              x             1
                       (       2                             1              )
                   
                 xR2


                                                                            R2

                                                                                                                
                                                                                         f      ( x|)             2
                                                                                          x              2
                                                                                              2
                                                                                                                      
                                                                                         f      ( x|)           1
                                                                                           x             1
                                                                                              1

                 



                            P                                f      ( x|)dx            
                              FA                                 x              1
                                                                    1
                                                       xR2

## Page 28

[No extractable text; scanned page or image]

## Page 29

[No extractable text; scanned page or image]

## Page 30

R1                 




                                                 R1      R2
                                                          
                                        Pr 
        =      +(      −    )     f    (x)dx
mini-max     22       12     22       x        2
                                         2
                                 R1

## Page 31


                                                   R1, R2 are chosen in such a way that
                                                   risk does not depend on Pr(1)


Given regions R1, R2 that
minimizes risk, varies
linearly with Pr(1)


                                                                                                            Pr(1)

                        for a given Pr(1) and
                                                                                            Minimum Bayesian risk as
                        regions R1, R2 that minimize risk
                                                                                            a function of Pr(1)

## Page 32

[No extractable text; scanned page or image]

## Page 33

[No extractable text; scanned page or image]

## Page 34








## Page 35




                       g   ( x)= −C                      x
                          i                      (     i      )

                       g    ( x)    =     f   (x|)
                          i                                i



## Page 36

[No extractable text; scanned page or image]

## Page 37

T
                            d                                                                                            d                                                                                                                                                                    d d
x                                                   μ=                  E              x                                                         C=                    E                  x−μ                                 x−μ                                       
                                                                                                                                                                                     (                              )(                                 )
                                                                                                                                                                                                                                                                  


                                                                                                                                  x

## Page 38

[No extractable text; scanned page or image]

## Page 39

d k            T        k
       A               z=A x


                      T        T             T
μ  =E     z  =E    A x    =A     E  x   =A μ
z                                         x

## Page 40

C
                                                                   T
                                                   C=UΛU




                                                                           x

            −1/2             −1/2
A=UΛ                      Λ       =diag          1,    2,...,     d
                                             (                           )
also
            −1/2   T
A=UΛ            U

## Page 41



C

## Page 42



  2

## Page 43

[No extractable text; scanned page or image]

## Page 44

T
                                                                                    1                                −1                            d                           1
g    ( x)     =    ln     f  (x)+ln Pr                                   = −            x−μ                  C            x−μ               −       ln 2               −       ln     C       +ln Pr             
   i                                    i                     (      i)             2   (              i)          i     (               i)        2        (          )       2             i                    (      i)

                                                                g    ( x)=         g     ( x)
                                                                   i                    j




                                                                                                                                                               x1
                                                         x0

## Page 45

[No extractable text; scanned page or image]

## Page 46

[No extractable text; scanned page or image]

## Page 47

[No extractable text; scanned page or image]

## Page 48

f(x|)
f(x|)

f(x|)                                                    f(x|)

f(x|)                                                    f(x|)

## Page 49

[No extractable text; scanned page or image]

## Page 50

x1

x0

## Page 51

Mahalanobis distance between x and i

## Page 52

[No extractable text; scanned page or image]

## Page 53

f(x|)                                                                        f(x|)

f(x|)                                                                        f(x|)

## Page 54

f(x|)                                                      f(x|)

## Page 55

2
                                                     d
                                                              x     −
                                                           (     j           ij)
                                               1
g    ( x)=lnPr                  
   i                          (      i)        2                         2
                                          −       
                                                                   
                                                    j=1                  j

                                                                              2
                                                              C=I

                                                     1                         2
  g    ( x)=lnPr                           −                  x−μ
     i                           (     i)                                  i
                                                         2
                                                  2







                            Euclidean distance between x and i

## Page 56

[No extractable text; scanned page or image]

## Page 57

T


h( x)=h( x)−h        ( x)=0       w            x−x       =0
          i         j                          (       0)

## Page 58

x

## Page 59

x

## Page 60

fx(x |i) and Pr(i).





                     fx(x |i)
                                                             i

                i

                            1                    1            T
                                                                  −1           
f( |,θ       )=                       exp     −     x−μ        C      x−μ
x x      i   i            d/ 2     1/ 2            (       i)     i  (       i)
                                                 2
                     2        C                                               
                   (     )        i

## Page 61

fx(x|i)

## Page 62

D1 = x1,1,x2,1,...,xN        ,1
                               c1

2
                                                                                                        ˆ
                                                                               f     ( |,θ                   )
                                                                                  x x              2       2
                                                               θˆ
                                                                   2


                                                               ˆ
                                                               θ
                                                                  c






                                                                                    

## Page 63

xk,iDi

## Page 64

fx(xk,i| i)

                                                                                                                                                                                                     Di


                                                                                                                                                              

       f(Di|i)
                                                                                                                              xk,i            Di
                                                                                                                       Nci
                                                                                             f (Di      |i    )              f        k ,i  |i
                                                                                                                  =            x (x               )
                                                                                                                       k=1
                                                                                   ML


ln f(Di|i)

## Page 65

xk,i
                    l

## Page 66

[No extractable text; scanned page or image]

## Page 67

[No extractable text; scanned page or image]

## Page 68

[No extractable text; scanned page or image]

## Page 69

i                                                                              Ci


                                                                                           N
                                                                                              ci
                                                                                  1
                                                          μˆ            =                          x
                                                              i ,ML                                   k
                                                                                          
                                                                                N
                                                                                     ci    k=1



                                                                                             i

Ci

## Page 70

x 


                                       Ni         d
                                                               x                         1−x
                                                                 k ,j                          k ,j
f     (D       |, p)           =                        p            (1−        p     )
   x                                                         k                      k
                                     
                                       j=1      k=1


p    =       p    ,...,p
               1               d

## Page 71

D=         x  ,y     ,   x   ,y      ,    ,   x   ,y
                                                           (    1    1) (     2     2)         (   N     N)

            N     =    S
                k        k


                 N                            1
                    k
ˆ
Pr          =                     μˆ   =                x
    (   k)                           k
                                                   
                  N                          N
                                                k  xS
                                                       k





                1                                   T
     ˆ
    C     =                x−μˆ          x−μˆ
        k                 (        k)(          k)
                    
               N
                  kxSk





                              c
                         1
                 ˆ                     ˆ
                C=                NC
                                     k   k
                             
                         N
                             k=1

## Page 72

[No extractable text; scanned page or image]

## Page 73

[No extractable text; scanned page or image]

## Page 74

[No extractable text; scanned page or image]

## Page 75

[No extractable text; scanned page or image]

## Page 76

[No extractable text; scanned page or image]

## Page 77

[No extractable text; scanned page or image]

## Page 78

[No extractable text; scanned page or image]

## Page 79

[No extractable text; scanned page or image]

## Page 80

[No extractable text; scanned page or image]

## Page 81

x

                       2
f  x        N   ,
x(     1)       (  1    )

                        2
f  x        N   ,
x(      2)      (  2     )


              ’

## Page 82

[No extractable text; scanned page or image]

## Page 83

x

     ~

             x

D/A

                          x ( n)=A p (n−n0)+w( n)
DSP
            A/D

            DSP

## Page 84

f ( x |)                             f ( x |)
        1                                      2

                        ’
               1             2
                                       




                        ’
               1            2                                  x
                                       

## Page 85

f ( x |)                                f ( x |)
        1                                         2

                 1        ’  2
                                          



                          ’
                1             2
                                         

## Page 86

Pr(x     '2)




                  D’=3

                          D’=2

                                       D’=1

                                                        D’=0

## Page 87

d > 1

## Page 88


                                  

## Page 89


                                                                     



   P  =  Pr      xR         TP  / (TP  +  FP)
            (  2        2)

A=Pr          S+Pr            R      TP+TN           TP+TN+FP+FN                   = 1−P
         (  1)          (   2)       (             ) (                             )          e

## Page 90

[No extractable text; scanned page or image]

## Page 91

Precision
                       Sensitivity

                              Pr   xR                 Pr      xR
                                  (       2   2)            (  2        2)
Pr  xR                 Pr  xR
   (       1   1)            (  1       1)
                Specificity



         
         y 

## Page 92

[No extractable text; scanned page or image]

## Page 93

TEST
                                                                                  Pr( −|healthy)
                                                             ‒ ‒ ‒ ‒ ‒ + ‒ ‒ ‒ ‒

                                             TEST
                                                             + ‒ + + + + + + + ‒

                                             TEST
                                                              +

## Page 94

[No extractable text; scanned page or image]

## Page 95

[No extractable text; scanned page or image]

## Page 96

Pr   +  sick  Pr  sick
                                     (        )   (      )
Pr  sick  + =                                                               =0.062
   (        )
                Pr  +  healthy    Pr  healthy    +Pr   +  sick  Pr   sick
                   (            )    (         )      (        )    (     )



                                            ‒

## Page 97

[No extractable text; scanned page or image]

## Page 98

TP
P=
  TP+FP

    TP
R=
  TP+FN

## Page 99

TP
                                             P=
                                               TP+FP
                                                 TP
                                             R=
                                               TP+FN





                                     
                 

                     

## Page 100

2                 

2




## Page 101

                                       

## Page 102

[No extractable text; scanned page or image]
