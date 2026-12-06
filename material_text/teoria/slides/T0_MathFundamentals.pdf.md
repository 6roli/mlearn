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

                X : Ω → 





                                                                                                3

## Page 4

Characterizacion of a random variable

The density function f(x) charactereizes X:

Property 1. It is non-negative.

                                                                                                                 bProperty 2. The area under an interval
                                               Pr ( a ≤ x ≤ b )        f x ( x ) dx is the probability that X takes values                                       =∫a
within that interval.
Property 3. The joint density of several
independent variables is the product of                                                                               f xy ( x , y )                                               =  f x ( x ) f y ( y )
density functions.



                            fx(x)                     Example 1.  f(x)  for a real-valued Gaussian
                       random variable
                                                                     x − m x 2                                            1                                                 exp −                                                                                      if x ∈                                                                f x ( x ) =                                                                                                                  2                                                                                            2                                                                                                                         2σx                                             2πσx                                                                                                                                                


            a  b                        x
                                                                                                  4

## Page 5

The characterization is simpler if it is built from the statistical moments:



                                 ∞
Mean    m x = E { x}       xf x ( x ) dx                Average value               =∫−∞

                                   ∞
Power    Px = E  x 2       x 2  f x ( x ) dx                  {   }                =∫−∞

                                               ∞
Cross-correlation    rxy = E { xy}     xy f xy ( x , y ) dxdy                      =∫−∞
                                         ∞
                                                   Dispersion aroundVariance σx2 = E  x − m x 2 =    x − m x 2  f x ( x ) dx                   {       }                         ∫−∞                                                   the mean
                                                       fx(x)


                              σx2



                          mx               x                                        5

## Page 6

Cross-covariance


                                             ∞
                          =                                                  ( x                                − E { x} ) ( y            x − E { x} ) ( y    c xy = E {(                   − E { y} )}                            ∫−∞          − E { y} ) f xy ( x , y ) dxdy
If random variables are independent:


             ∞
                                      =    c xy =     ( x            − E { x} ) ( y                    − E { y} ) f x ( x ) f y ( y ) dxdy       ∫−∞
             ∞                        ∞
      =                                         = 0                ( x            − E { x} ) f x ( x ) dx    ( y                            − E { y} ) f y ( y ) dy       ∫−∞              ∫−∞

then, they are uncorrelated. The reverse implication is only valid for
Gaussian random variables.





                                                                                                 6

## Page 7

Histogram equalisation
 Example 2: Each pixel is interpreted as an observation of a random variable





                       Equalised image                              ImagenOriginaloriginalimage

   x 104                                                                                                                                                                      x 104

 4                                                                                                                    250                                                                    4

3.5                                                                                                                                                                                      3.5
                                                                                                                       200
 3                                                                                                                                                         3

2.5                                                                                                                    150                                                                                2.5

 2                                                                                                                    100                                                                    2

1.5                                                                                                                                                                                      1.5
                                                                                                                        50
  1                                                                                                                                                         1

0.5                                                                                                                   0 0          50          100         150         200         250                           0.5
  0                                         Cumulative function                           0
   0          50         100        150         200         250                                                                                               0          50         100         150         200         250
                                                                               x                                                        7                      FX ( x )         f X (λ) d λ                       =∫−∞

## Page 8

Characterizacion of a vector random variable
                                                                 x (1) 
                                                                       Arrange the random variables in a vector           x (2)                                                                                                                   x =  and define a joint density function.                                                                                                        
                                                                     
                                                                 x ( d ) 
  Example 3: Joint Gaussian probability density function for the
  elements of x
                                 1              1            T    −1                          d ×1                       =                                         exp                                                                                                           if x ∈   d=2                          f x ( x )                                                                                               −   ( x − m ) C  ( x − m )                                                                  d                                           ( 2π) det(C)       2                      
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
                                                                  5   x(1)
                                              0                                                               8                          -5                                -5                                    x(0)

## Page 9

The first and second order moments are now defined as

                               E { x (1)} 
                                                           E { x (2)}                                                          =                 Average valueMean    m x = E { x}                                                                               
                                       
                                                  E { x ( d )} 
Correlation matrix

                                           2                                                             E  x (1)     E { x (1) x (2)}   E { x (1) x ( N )}                           {     }                                                                                
                                                                                      2                                                                                                                            x (2)                   E { x (2) x (1)}   E                          E { x (2) x ( N )}                                T                                        {                                              }                                                                                                                               =      R x = E { xx }                                                                                                                                                                                                                                        
                                                                                                                       2                                                                                                   E { x ( N ) x (1)}  E { x ( N ) x (2)}   E  x ( N )                                                         {      }                                                                                
                         Contains  all  possible  correlations and
                             cross-correlations between the elements
                              of vector x

                                                                                                9

## Page 10

Covariance matrix

                   =          ( x − m )( x − m )TC x = E {                     }
                                         2                                                                               E                x (1) − m (1)                           E {( x (1)                                    − m (1) )( x (2) − m (2) )}               {                         }                                                                                                    
                                                                                                   2                                                                                                                                                 x (2) − m (2)                                  E {( x (2)            − m (2) )( x (1) − m (1) )}      E {                                                     }                                                                                                            =                                                                    =
                                                                                                                                                                                                                                                                                             
                                                                                                                                                       2                                                                                                                                                                             x ( N ) − m ( N )    E {( x ( N )            − m ( N ) )( x (1) − m (1) )}                E {                                                                                }                                                                                                    

  = R x − mm T


                              Contains  all  possible  covariances  and
                                 cross-covariances between the elements of
                                vector x

                                                                                                      10

## Page 11

Correlation function

                                           2                                                             E  x (1)     E { x (1) x (2)}   E { x (1) x ( N )}                           {     }                                                                                
                                                                                      2                                                                                                                            x (2)                   E { x (2) x (1)}   E                          E { x (2) x ( N )}                         H                                        {                                              }                                                                                                                               =      R x = E { xx }                                                                                                                                                                                                                                        
                                                                                                                       2                                                                                                   E { x ( N ) x (1)}  E { x ( N ) x (2)}   E  x ( N )                                                         {      }                                                                                


                                                                               rx ( 0 )
                                                                               rx (1)                                                                   rx =                                                                                       
                                           
                                  rx ( N                                                             − 1) 
                                                          − k )                                                      = rx (                        Property 1. Hermitian symmetry  rx ( k )
                        Property 2. Its maximum is in k = 0, and it is
                          the power of x(n)

                                                                                                  11

## Page 12

Cross-correlation

                           E { x (1) y (1)}   E { x (1) y ( k )}   E { x (1) y ( N )} 
                                                                                                     E { x (2) y (1)}   E { x (2) y ( k )}   E { x (2) y ( N )}                             T                                                                                                         =     R xy = E { xy }                                                                                                                                                     
                                                                                    
                                           E { x ( N ) y (1)}   E { x ( N ) y ( k )}   E { x ( N ) y ( N )} 

                                                 E { x (1) y ( k )} 
                                                                                              E { x (2) y ( k )}                                                                                               =                          rxy = E { xy ( k )}                                                                                                                               
                                                               
                                                                               E { x ( N ) y ( k )} 

Cross-correlation is a measure of
                            MSE = E  y ( n ) − x ( n + k ) 2 =similarity    between    random              {              }
variables:  the  larger  it  is,  the                                                       + k ) y ( n )} =                                     = rx (0) + ry (0) − 2 E { x ( nlower is the error.
                                     = rx (0) + ry (0) − 2 rxy ( k ) ≥ 0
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


 x             : Random variable
 x(n)        : Temporal sequence                                                                          x (1) 
 X(f )       : Fourier transform of a temporal sequence                                                                                               N       x (2)x , x     : Column vector                       x ∈ C   ; x =       
                                                                               xT ,  xT  : Row vector, transpose of x                                                                               
                                                                          x ( N ) 


X , X     : Matrix
XT , XT : Transpose matrix X


                                                                                      N −1
 xT y       : Scalar product between vectores x and y    x T y      x (i ) y (i )                         =∑
                                                                                                                                                                                                                i = 0





                                                                                               14

## Page 15

Notation (II)

x yT       : Outer product between vectors x and y

                            x (1) y (1)   x (1) y (2)    x (1) y ( N ) 
                                                                                                   T    x (2) y (1)   x (2) y (2)   x (2) y ( N )                                                                                   xy =
                                                             
                                                                   
                            x ( N ) y (1)  x ( N ) y (2)   x ( N ) y ( N ) 

C y        : Matrix-vector product

                                            N −1             
                                              c (0, i ) y (i )              ∑                                                                = 0                                                            T               i                                c 0           N −1                                                                                             T                             c1             c (1, i ) y (i )                                                 ∑               Cy =                            y =                                                                                                                               i = 0                                                                                                               
                                 T                                                                                                              c N −1        N −1                                                           
                                             c ( N − 1, i ) y (i )            ∑                                            i = 0                

                                                                                               15

## Page 16

Norms and Schwarz’s inequality

The norm is defined using the scalar product <·,·>

-  Given a escalar product <·,·>, the norm is   v =   v , v

                                                   N
                                                                          2
               x, y = y T x,  x                          =  x T x =                                              xi-  Examples…                  ∑                                                2
                                                                                                                        i =1
                                                                N  M                                                                                                  2
                                          =          X, Y = Tr ( Y                                        T X )                                                          ,  X =  Tr ( X                                                                 T X )                     ∑∑                                                             xi , j  = X F
                                                                                                                                                        i =1   j =1

                                                                                    2
                                                                                                              x                 x (t ), y (t ) = ∫ x (t ) y (t ) dt ,   x (t ) =  ∫ x (t )  dt =  E

                                                                        2
             X , Y = E { X Y } ,  X =  E X   = σX                                                                                    2 + m X2                                         {   }
Schwarz’s inequality (valid in all cases):
                                                  2        2     2
                         x, y  ≤ x  y

Equality condition is satisfied when…
                                                  2        2     2
                         x , y  = x  y   ⇔    ∃k ,  x = k ·y                                                                                                       16

## Page 17

Matrix operators
                                        N
                   N × NTrace       A ∈   ⇒  Tr( A )                       A ]               =∑ [                                                                                                              i , i
                                                                                               i =1
                                              N                  M
                                        = Tr( BA ) =  A ∈  N × M , B ∈  M × N ⇒  Tr( AB ) =                                        BA ]                            AB ]                ∑ [                         ∑ [                                                                                                                                  i , i                                                                                                                                                                                         i , i
                                                                                                               i =1                                                   i =1
    Tr( ABC) = Tr( BCA ) = Tr(CAB )

Determinant
       A ∈  N × N , B ∈  N × N ⇒  det( AB ) = det( A )det( B )
             det( ABC) = det( A )det( B )det(C)

Frobenius’ (or Euclidean) norm
                                 N
                                                   2             N ×1                    =                                             xx      x ∈   ⇒  x                       T               T                               xi  =  x x =  Tr (                                                                      )            ∑                             F
                                                                              i =1

                                   N  M                                                            2
                      =                                           =  Tr                             XT X                                     XXT    X ∈  N × M ⇒  X                                    xi , j  =  Tr (                                                                      )                                                                               (                                                                                       )            ∑∑                               F
                                                                                    i =1   j =1
                                                                                                       17

## Page 18

Inverse of a matrix product
          A ∈  N × N , B ∈  N × N ⇒   ( AB ) −1 = B −1 A −1

Inversion lemma (Woodbury’s identity)

                        C  + VA U                                 VA                   ( A + UCV ) −1 = A −1 − A −1 U (   −1        −1    −1     −1                                                                     )

… particular case

                                                     −1   H   −1                                     −1                          H          −1 A uu A           A + kuu                       = A  −                      (                                   )                                                        1    H   −1                              + u A u                                                               k





                                                                                                      18

## Page 19

Eigenvalues and eigenvectors of a matrix


The eigenvectors of a matrix A ∈ N × N are those vectors whose norm is
not altered after being transformed:

                    Aq = λq
                       ⇓
                                   ( A − λI ) q = 0
                       ⇓
                P (λ) = det ( A − λI ) = 0

This equation is a polynomial in λ (characteristic polynomial of A), that
has N roots. Hence, A has N eigenvalues λi  i=1,…,N (possibly multiple).
Not all matrices can be diagonalised using the eigenvectors. Only in those
cases where each eigenvalue is associated to a vector space (generated by
the eigenvectors) of dimension equal to the multiplicity of the eigenvalue.


                                                                                                  19

## Page 20

Properties of the correlation and covariance matrices


P1. Rx is symmetric R = R T ,   R ∈  N × N

P2. Rx is positive semidefinite:   y T R x y ≥ 0   ∀y

P3. The eigenvalues of Rx are real and non-negative.

P4. The trace of a matrix is the sum of its eigevalues.

P5. The  eigenvalues  of Rx are bounded by the maximum and the
minimum of of the power spectral density of x(n).

                                                    = Q Λ Q TP6. The eigenvectors of Rx are orthogonal, so we can write R x

P7. R −x 1 = R −x T




                                                                                                 20

## Page 21

Symmetric matrices

A square matrix is symmetric if R = R T ,   R ∈  N × N



Spectral decomposition theorem
A symmetric matrix R can always diagonalize using a base of orthonormal
eigenvectors with real eigenvalues.

 R = QΛQ T ,  λi q i = Rq i ,  λi ∈  ,    q i = 1
 Q = [ q1  q 2   ··· q N ]              ∈  N × N ,  q i ∈  N ×1 , QQ T = Q T Q = I , Q −1 = Q T
     λ              λ                          ≥ λ Λ = diag [                                                1                                                       2                 1 , λ2 ,..., λN ]    with                              ≥ ... ≥ λN





                                                                                    21

## Page 22

Positive semidefinite matrices:     v T Rv ≥ 0, ∀≠v  0 ∈  N×1

  A symmetric matrix is positive semidefinite if
          all eigenvalues are positive: λ                         ≥ 0, ∀i                                                                                 i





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

Maximization or minimization of f(x) with restrictions on x ∈M×1:

       optimize  f ( x ) with g i ( x ) ≤ 0 and/or g j ( x ) = 0     i , j = 1,..., K

Computation of a solution based on the method of Lagrange multipliers:
     1.  Build the Lagrangian function:

                                               K
            µ                   µ                          = f ( x )                                                                                                                         i g i ( x )                  L ( x, {                                                                                i } )                   +∑
                                                                                                               i =1
     2. Equate the gradient to zero and solve the equation to obtain the
        possible values of x, that depend on the Lagrange multipliers λi
                                              K
           ∇                       = ∇                           ∇           µ                   µ                                                                                                                        i                                                                        i } )                             x L ( x , {                                                                      x g i ( x ) = 0                                                  x f ( x ) + ∑
                                                                                                              i =1
     3.  Select the solution among the possible values of x for which f(x) is
      maximum/minimum and all restrictions are satisfied simultaneously.


                                                                                                  24

## Page 25

Constrained optimization

The derivation  of the Lagrangian provides the  sufficient condition  if the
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

In many optimization problems we  are  interested  in determining the
gradient of a real scalar function with a vector variable:
                                          ∂f (h ) 
                                                                                 ∂h (1)                                                
                ∇                                       h f (h ) =       
                                                                                 ∂f (h )                                                
                                          ∂h ( L )                                                 
Some useful cases are…

            ∇                             h a T h = a
            ∇                             h h T a = a
            ∇                             h h T h = 2h
                             2 Rh       si R T = R                                T                 ∇                             h h Rh =          T             T                                                        si R ≠ R                                         ( R                           + R  ) h                                                     


                                                                                                  27
