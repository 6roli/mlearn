# T0_MathFundamentals.pdf

## Page 1

Basic math for machine learning

                                     1

## Page 2

CONTENTS
1. Random variables
2. Matrix algebra: operators, norms and eigenvectors
3. Optimization with restrictions
4. Derivation of real variable functions



                                                                         2

## Page 3

Definition of a random variable

Definition: A random variable X is an application from the result of a
random experiment to a real value:
                             X :Ω     →
                                            



                                                                                             3

## Page 4

Characterizacion of a random variable


The density function f(x) charactereizes X:


Property 1. It is non-negative.

                                                                                                                            b
Property 2. The area under an interval
                                                                                            Pr     a≤     x≤b                 f  ( x )dx
                                                                                                 (                 )            x
is the probability that X takes values
                                                                                                                     =   ∫a
within that interval.

Property 3. The joint density of several

independent variables is the product of                                                                         =
                                                                                                fxy  (x ,  y)       fx  ( x )  fy( y)
density functions.




                                    fx(x)
                                                         Example 1. f(x) for a real-valued Gaussian

                                                         random variable

                                                                                                                            2
                                                                                                                             
                                                                                                                 x−m
                                                                                            1                             x
                                                                          f  ( x)=                  exp−                              if x∈
                                                                           x                                            2
                                                                                                 2
                                                                                                                             
                                                                                                                   2σ
                                                                                         2πσ                            x
                                                                                                 x                           



                     a b                                         x
                                                                                                                                                                          4

## Page 5

The characterization is simpler if it is built from the statistical moments:


                                                     ∞

                                =                                                                         Average value
Mean                      mx        E { x}              xfx( x )dx
                                              =∫−∞

                                                        ∞
                                             2                 2
Power                      P    =  E      x                 x     f  ( x )dx
                             x                                      x
                                       {      }
                                                 =∫−∞

                                                                           ∞

Cross-correlation                              r    =   E xy                  xy f      ( x , y )dxdy
                                                xy         {     }                   xy
                                                                    =∫−∞
                                                                  ∞
                                                      2                          2
                             2
                         σ      =            −             =            −                                  Dispersion around
Variance                     x      E     x     mx                   x     mx       fx( x )dx
                                       {                }
                                                              ∫−∞
                                                                                                           the mean

                                                                        fx(x)



                                                                          2
                                                                     σx





                                                                                                  x
                                                                    mx                                                                                                     5

## Page 6

Cross-covariance

                                                         ∞
     c    =  E     x−E { x}        y−E { y}         =        x−E { x}        y−E { y}        f   ( x , y )dxdy
       xy       {(              )(              )}         (              )(               ) xy
                                                         −∞
                                                       ∫

If random variables are independent:

                 ∞
       c   =         x−E { x}        y−E { y}        f( x )f   ( y )dxdy    =
        xy         (             )(               )   x       y
              ∫−∞
                 ∞                               ∞
           =         x−E x          f  ( x )dx       y−E y           f  ( y )dy  =0
                   (        { })     x             (         { })     y
              ∫−∞                              ∫−∞

then, they are uncorrelated. The reverse implication is only valid for
Gaussian random variables.





                                                                                                                                           6

## Page 7

Histogram equalisation

     Example 2: Each pixel is interpreted as an observation of a random variable










                                                                                    Equalised image                                                                                                                                                                     IOmraiggienna lorimigaingael
    x 104                                                                                                                                                                                                              x 104
  4                                                                                                                 250                                                                                              4
3.5                                                                                                                                                                                                                3.5
                                                                                                                    200
  3                                                                                                                                                                                                                  3
                                                                                                                    150
2.5                                                                                                                                                                                                                2.5
  2                                                                                                                 100                                                                                              2
1.5                                                                                                                                                                                                                1.5
                                                                                                                     50
  1                                                                                                                                                                                                                  1
0.5                                                                                                                   0                                                                                            0.5
                                                                                                                       0           50         100         150        200         250
  0                                                                                                                                                                                                                  0
                                                                                                                           Cumulative function
   0              50             100             150             200            250                                                                                                                                   0              50              100            150             200             250
                                                                                                                                                       x
                                                                                                                                                                                                                                                                                                                                                         7
                                                                                                                    F        ( x)                            f       (λ)dλ
                                                                                                                        X                                        X
                                                                                                                                          =∫−∞

## Page 8

Characterizacion of a vector random variable

                                                                                                          x(1)

                                                                                                                  
    Arrange the random variables in a vector                                                                x(2)
                                                                                                                  
                                                                                                   x
    and define a joint density function.                                                              =           
                                                                                                              
                                                                                                                  
                                                                                                            x ( d)
                                                                                                                  


    Example 3: Joint Gaussian probability density function for the

    elements of x

                                                                 1                       1             T     −                                 ×
                                                                                                               1                                d1
      d=2                                 f  ( x)=                            exp      −      x−m          C      x−m              if x∈
                                           x                                               (          )         (         )                
                                                                 d
                                                                                         2                                  
                                                          2π       det(C)
                                                         (     )

0.35

0.3

0.25

0.2

0.15

0.1

0.05

   0
  5


              0
                                                                                    5
    x(1)
                                                         0
                                                                                                                                                                  8
                          -5
                               -5
                                                           x(0)

## Page 9

The first and second order moments are now defined as



                                  E {x(1)}

                                             
                                   E {x(2)}
                                             
                 m    =E    x
Mean                x      { }                            Average value
                               =             
                                        
                                             
                                  E {x ( d)}
                                             


Correlation matrix

                                             2
                                                                                            
                                    E   x(1)         E {x(1) x(2)}          E {x(1) x (N)}
                                      {       }
                                                                                            
                                                                2
                                                                                            
                          T       E {x(2) x(1)}       E   x(2)              E {x(2) x (N)}
                                                       {        }                           
             R   =E    xx
                x     {     }
                              =                                                             
                                                                                 
                                                                                            
                                                                                         2
                                                                                            
                                  E {x (N ) x(1)}   E {x (N ) x(2)}          E   x (N)
                                                                                {         }
                                                                                            


                                    Contains all        possible     correlations and

                                    cross-correlations between the elements

                                    of vector x



                                                                                                                  9

## Page 10

Covariance matrix

                            T
C   =E     x−m      x−m         =
  x       (       )(       )
        {                     }

                                  2
                                                                                                                    
                 E   x(1)−m(1)                   E  (x(1)−m(1))(x(2)−m(2))              
                                                   {                                }
                   {               }
                                                                                                                    
                                                                           2
                                                                                                                    
         E   x(2)−m(2)        x(1)−m(1)                 E    x(2)−m(2)
           {(              )(              )}                                           
                                                          {                }                                        
    =                                                                                                                  =
                                                                                                                    
                                                                                                     
                                                                                                                    
                                                                                                                  2
                                                                                                                    
        E   x (N)−m (N)        x(1)−m(1)                                                     E    x (N)−m (N)
          {(                )(              )}                                          
                                                                                                {                  }
                                                                                                                    


                 T
    =R    −mm
         x





                                                Contains       all    possible      covariances        and

                                                cross-covariances between the elements of

                                                vector x



                                                                                                                                   10

## Page 11

Correlation function

                                              2
                                                                                             
                                    E   x(1)          E {x(1) x(2)}          E {x(1) x (N)}
                                      {        }
                                                                                             
                                                                 2
                                                                                             
                           H       E {x(2) x(1)}       E   x(2)              E {x(2) x (N)}
                                                        {        }                           
             R   =E    xx
               x      {     }
                              =                                                              
                                                                                  
                                                                                             
                                                                                          2
                                                                                             
                                  E {x (N ) x(1)}    E {x (N ) x(2)}          E   x (N)
                                                                                 {         }
                                                                                             




                                         r( 0)   
                                           x

                                                 
                                          rx(1)
                                                 
                                rx
                                    =            
                                            
                                                 
                                       r   N−1
                                      x  (      )
                                                 


                                                                                   r  k   =r    −k
                                    Property 1. Hermitian symmetry                  x( )     x(    )

                                    Property 2. Its maximum is in k = 0, and it is

                                    the power of x(n)



                                                                                                                      11

## Page 12

Cross-correlation



                                            E x(1) y(1)                           E x(1) y ( k)                         E x(1) y (N)             
                                                   {               }                  {                }                  {                 }
                                                                                                                                                 
                                               E {x(2) y(1)}                      E {x(2) y ( k)}                     E {x(2) y (N)}
                                   T
                                                                                                                                                 
              R       =E       xy
                  xy         {       }
                                        =                                                                                                        
                                                                                                                               
                                                                                                                                                 
                                            E {x (N ) y(1)}                     E {x (N ) y ( k)}                   E {x (N ) y (N)}
                                                                                                                                                 




                                                                                  E {x(1) y ( k)}

                                                                                                            
                                                                                     E {x(2) y ( k)}
                                                                                                            
                                                   r     =E       xy ( k)
                                                     xy         {           }
                                                                               =                            
                                                                                                
                                                                                                            
                                                                                  E {x (N ) y ( k)}
                                                                                                            



Cross-correlation is a measure of
                                                                                                                                 2
                                                                                 MSE=E                y ( n)−x (n+k)                 =
similarity                  between                  random                                       {                               }

variables: the larger it is, the
                                                                                            =r(0)+r(0)−2E {x (n+k ) y ( n)}=
                                                                                                 x           y
lower is the error.
                                                                                            =r(0)+r(0)−2r                      ( k)≥0
                                                                                                 x           y              xy

                                                                                                                                                                                12

## Page 13

CONTENTS
1. Random variables
2. Matrix algebra: operators, norms and eigenvectors
3. Optimization with restrictions
4. Derivation of real variable functions



                                                                                         13

## Page 14

Notation (I)



x                 : Random variable
x(n)              : Temporal sequence
                                                                                                                         x(1)
X(f )             : Fourier transform of a temporal sequence                                                                     
                                                                                                                          x(2)
                                                                                                           N
                                                                                                                                 
x , x             : Column vector                                                                    ∈C       ;
                                                                                                  x              x
                                                                                                                    =            
                                                                                                                             
xT , xT : Row vector, transpose of x
                                                                                                                                 
                                                                                                                         x (N)
                                                                                                                                 


X , X             : Matrix
XT , XT : Transpose matrix X

                                                                                                                   N−1
                                                                                                          T
xT y              : Scalar product between vectores x and y                                            x y              x (i ) y (i)
                                                                                                              =∑
                                                                                                                   i=0




                                                                                                                                                            14

## Page 15

Notation (II)




x yT             : Outer product between vectors x and y


                                           x(1) y(1)          x(1) y(2)                x(1) y (N)

                                                                                                        
                                   T        x(2) y(1)         x(2) y(2)                 x(2) y (N)
                                                                                                        
                               xy
                                      =                                                                 
                                                                                            
                                                                                                        
                                         x (N ) y(1)         x (N ) y(2)              x (N ) y (N)




C y              : Matrix-vector product


                                                                     N−1
                                                                                            

                                                                          c(0, i ) y (i)
                                                                                            
                                                                    ∑
                                                                     i=0
                                                   T                                        
                                              c      
                                                   0                 N−1
                                                                                            
                                                  T  
                                                                                            
                                                 c                        c(1, i ) y (i)
                                                   1
                                                                  ∑
                                     Cy    =            y  =                                
                                                                     i=0
                                                     
                                                                                           
                                                     
                                                  T                           
                                                                                            
                                                cN−1
                                                                N−1
                                                                                            

                                                                      c (N   −1, i ) y (i)
                                                                ∑
                                                                 i=0                        
                                                                                            



                                                                                                                                                            15

## Page 16

Norms and Schwarz’s inequality


The norm is defined using the scalar product <·,·>


-  Given a escalar product <·,·>, the norm is                          v  =      v ,v


                                                                   N
                                                                          2
                                    T                   T
                         x, y   =y x,        x    =    x x             x
-  Examples…                                   2             = ∑        i
                                                                  i=1
                                                                                     N   M
                                                                                                 2
                                            T                           T
                         X, Y     =Tr    Y X      ,    X   =    Tr    X X      =             x      =   X
                                        (       )                   (       )       ∑∑        i ,j
                                                                                                           F
                                                                                    i=1j=1

                                                                                    2
                         x (t), y (t)  =    x (t ) y (t )dt,   x (t)  =       x (t)  dt  =     E
                                                                                                 x
                                          ∫                                ∫

                                                                        2
                                                                                   2       2
                          X ,Y    =  E X Y      ,     X   =    E    X       =   σ    +m
                                        {      }                                   X       X
                                                                  {      }

Schwarz’s inequality (valid in all cases):

                                                  2       2     2
                                           x, y     ≤  x     y


Equality condition is satisfied when…

                                                  2        2     2
                                           x ,y     =   x     y          ⇔         ∃k,     x=k·y
                                                                                                                              16

## Page 17

Matrix operators

                                                                                               N
                                              N ×N
Trace
                              A∈                            ⇒           Tr( A)                         A
                                         
                                                                                        =    ∑[ ]i  ,i
                                                                                              i=1

                                                                                                               N                                                      M
                         N ×M                            M ×N
          A∈                      ,       B∈                            ⇒           Tr(AB)=                            AB              =Tr(BA)=                               BA
                                                                                                                  [          ]                                            [          ]
                                                                                                             ∑                   i ,i                                ∑                   i ,i
                                                                                                              i=1                                                     i=1

          Tr(ABC)=Tr(BCA)=Tr(CAB)



Determinant

                                               N ×N                          N ×N
                               A∈                      ,      B∈                            ⇒          det(AB)=det( A)det( B)
                                                                       

                               det(ABC)=det( A)det( B)det(C)




Frobenius’ (or Euclidean) norm

                                                                               N
                                  ×                                                        2
                                N   1                                                                       T                               T
                 x∈                         ⇒             x         =                 x        =        x x=                Tr        xx
                                                                                       i                                          (           )
                                                               F             ∑
                                                                              i=1

                                                                                    N      M
                                                                                                           2
                                 N ×M                                                                                                 T                                      T
                  X∈                            ⇒             X          =                        x            =        Tr        X X             =        Tr       XX
                                                                                                    i ,j                      (              )                   (              )
                                                                    F             ∑∑
                                                                                   i=1     j=1

                                                                                                                                                                                                                    17

## Page 18

Inverse of a matrix product
                              N ×N            N ×N                −1      −1  −1
                      A∈          ,   B∈             ⇒     (AB)      =B A
                                          


Inversion lemma (Woodbury’s identity)

                                                                             −1
                                    −1
                                            −1      −1       −1        −1            −1
                         +             =       −                +
                    (A     UCV)           A      A U C            VA U          VA
                                                         (                  )


… particular case

                                                       −1    H   −1
                                       −1
                                   H           −1   A uu A
                         A+kuu            =A      −
                       (              )                    H   −1
                                                     1
                                                      +u A u
                                                     k





                                                                                                             18

## Page 19

Eigenvalues and eigenvectors of a matrix

                                           N ×N
The eigenvectors of a matrix        A           are those vectors whose norm is
                                      ∈
not altered after being transformed:

                                      Aq=λq
                                           ⇓
                                    A−λI q=0
                                   (        )
                                           ⇓
                              P(λ)=det(A−λI)=0

This equation is a polynomial in λ(characteristic polynomial of A), that
                                                      i=1,…,N (possibly multiple).
has N roots. Hence, A has N eigenvalues λi
Not all matrices can be diagonalised using the eigenvectors. Only in those
cases where each eigenvalue is associated to a vector space (generated by
the eigenvectors) of dimension equal to the multiplicity of the eigenvalue.

                                                                                                       19

## Page 20

Properties of the correlation and covariance matrices


                                                        T                         N ×N
                                            R    =R        ,         R∈
                                                                              
P1. Rx is symmetric
                                                                      T
                                                                    y R y        ≥0        ∀y
                                                                            x
P2. Rx is positive semidefinite:

P3. The eigenvalues of Rx are real and non-negative.

P4. The trace of a matrix is the sum of its eigevalues.

P5. The eigenvalues of Rx are bounded by the maximum and the
minimum of of the power spectral density of x(n).

                                                                                                                                              T
                                                                                                                          R      =Q ΛQ
P6. The eigenvectors of Rx are orthogonal, so we can write                                                                    x
           −1         −T
P7.R           =R
           x          x



                                                                                                                                                                            20

## Page 21

Symmetric matrices

                                                                                                     T                                  N ×N
A square matrix is symmetric if                                                           =             ,                    ∈
                                                                                    R           R                      R           


Spectral decomposition theorem
A symmetric matrix R can always diagonalize using a base of orthonormal
eigenvectors with real eigenvalues.

                            T
   R      =QΛQ                 ,             λq         =Rq            ,            λ∈              ,              q        =1
                                                i    i               i                  i                             i
                                                                      N ×N                            N×1                     T             T                           −1             T
   Q=           q          q           ···        q         ∈                  ,      q     ∈                ,      QQ            =Q Q=I,                          Q          =Q
              [     1          2                      N   ]                              i      
    Λ     =diag            λ ,λ,...,λ                                  with λ≥λ                       ≥...≥λ
                          [    1      2              N]                               1           2                     N



                                                                                                                                                                                      21

## Page 22

T                              N×1
Positive semidefinite matrices:                        ≥0,     ∀     ≠    ∈
                                              v Rv                v    0     
        A symmetric matrix is positive semidefinite if
         all eigenvalues are positive:         λ ≥          ∀
                                                 i    0,       i




                                                                                                           22

## Page 23

CONTENTS
1. Random variables
2. Matrix algebra: operators, norms and eigenvectors
3. Optimization with restrictions
4. Derivation of real variable functions



                                                                                         23

## Page 24

Constrained optimization


Maximization or minimization of f(x) with restrictions on x ∈                                                                                                        M×1:

                   optimize  f( x)  with  g                                  ( x)≤0  and/or  g                            ( x)=0     i ,                j  =1,...,K
                                                                           i                                            j

Computation of a solution based on the method of Lagrange multipliers:

           1. Build the Lagrangian function:
                                                                                                                  K
                                                               L     x,{µ}               =     f( x)                   µg         ( x)
                                                                   (             i    )                    +    ∑          i    i
                                                                                                                 i=1

           2. Equate the gradient to zero and solve the equation to obtain the
                    possible values of x, that depend on the Lagrange multipliers λi
                                                                                                                   K
                                                ∇       L     x,      µ            = ∇          f  ( x)     +           µ∇           g    ( x)     =    0
                                                     x      (      { i})                    x                               i     x     i
                                                                                                                 ∑
                                                                                                                  i=1

           3. Select the solution among the possible values of x for which f(x) is
                    maximum/minimum and all restrictions are satisfied simultaneously.

                                                                                                                                                                                                                                    24

## Page 25

Constrained optimization
The derivation of the Lagrangian provides the sufficient condition if the
function is concave/convex. As an illustration: when only one restriction is
set, in the optimum point, the gradient of f(x) and g(z) are parallel…



                                                                                                   25

## Page 26

CONTENTS
1. Random variables
2. Matrix algebra: operators, norms and eigenvectors
3. Optimization with restrictions
4. Derivation of real variable functions



                                                                                         26

## Page 27

Derivation of scalar functions of real variables


In many optimization problems we are interested in determining the

gradient of a real scalar function with a vector variable:

                                                 ∂f(h)

                                                         
                                                   ∂h(1)
                                                         
                                    ∇   f(h)=            
                                      h              

                                                         
                                                  ∂f(h)
                                                         
                                                 ∂h ( L)
                                                         

Some useful cases are…


                               T
                          ∇a h=a
                             h

                                T
                          ∇h a=a
                             h

                                T
                          ∇h h=2h
                             h

                                                                T
                                                                 =
                                              2Rh         si  R      R
                                T       
                          ∇h Rh
                             h        = 
                                                  T             T
                                           R+R       h    si  R   ≠R
                                         (          )
                                        



                                                                                                                 27
