# T2_DecisionTheory_apuntes.pdf

## Page 1

[No extractable text; scanned page or image]

## Page 2

[No extractable text; scanned page or image]

## Page 3

D =  x , y   , x  , y   ,    , x  , y      (  1   1 ) (  2   2 )     (  N   N )
  feature vectors x    d                                                i
  labels or classes y                                                            ,                                                                 ,    ,                                                   i                   = 1                                                       2                                                                        c 
yˆ = h ( x )      
 x
                  |       |= 2




                          |       | 2

## Page 4

i e r

c  a s f  e s

## Page 5

[No extractable text; scanned page or image]

## Page 6

a a a  e   i R

                                                                                x1              i } i . w s
                                                                                        d                                                         x =                                                                                     
                                                                                                                                                                  xd 

                                           l s e                                                                                                 1,...,   c
                                                                                                                                             r W    )  r b b l   t o s l o
                                                                                                                      c
                                                                                                                                                                                                      '  o S                                                        Pr(                                                                            ),...,Pr(                                                                                     )                                                                      Pr                                                                                            = 1                                                                                   1                                                                                                             c                                                                                                  (                                                                                                                                                                                                              i )                            
                                                                                                                                                                                           i =1

      n   w →  e s f   r h m d l
                                                 x                                                                                                            ,...,  f                                                             x                                                                                          1 )                                                                                                                            c )o .                                                                           f x 1 (                                                                                                   x c (
   w →        g o e
                     P c ; 1 =    o ' →   r
            o s i
                                                                                                             c                                              f   x  Pr                                                                                                       j                                                                                                                        j )                                                   )   (                                             x j (                                                                                        f                                                                                                         f                                                              x                                                                            Pr                                                                                                                      x (                                                                                                                                                                                                           j                                                                                                         (                                                                                                                                                                                                                             j )                                                                                                     )                                                    x ) =                   Pr                             x                     =                                                                                                      x j (                                                              j                           (                                  )                                                                                                                                                                             i =1                                                       f                                 x )                                                      x (

              P  a b r l t d  s  n t e  a  e i n   h o y P a x 7 1 ;     r j
                         o  t e p o a i i i s I  x      v - r j

## Page 7

x      w ( 1 ;       r w   )  C i l
            LIKELIHOOD  PRIOR
 POSTERIOR =
               EVIDENCEr l a i i y
         c l

## Page 8

Pr    (     j )





Pr x    (     j   )

## Page 9

f  x  Pr                                                                           x                                                                                                                                                    j                                                                                                                                                                      j )                                                                   (                                                                          )   (                                    Pr  x =                                                    (     j   )                                                                                   f                                                 x )                                                                                 x (





                                    Observations
                                 x                                         Model of nature
                                                                 Pr  x                                                                                            (     j    )State of nature                                                  fx(x/j)

                   j

                                 A prioris
                                             Pr                                                                  (     j )

## Page 10

[No extractable text; scanned page or image]

## Page 11

t   a l     e e

## Page 12

[No extractable text; scanned page or image]

## Page 13

x     = arg max Pr  x                       MAP                 (    i   )
                     i



x                                     Pr (1 x )   if 2 is decided            Pr( e x ) =                  
                     Pr  x    if  is decided                                (  2   )        1                                    
            Pr( e ) = Pr(|  )Pr() + Pr(|   )Pr( )                                  2   1        1           1   2        2

## Page 14

1
                                         Pr  x     Pr  x                                                          (  1   )         (  2   )
                                   2




R2     R1    R2      R1

## Page 15

= arg max Pr  x = arg max Pr   f  x                             (    i   )                (    i )  x (         i )
           i            i



                        x0


f x  =  f x   = arg max Pr  x = arg max Pr   (  0   1 )     (  0    2 )                           (    i   )                (    i )
                       i           i



  Pr() = Pr( )  = arg max Pr  x = arg max f x          1           2                              (    i   )               (         i )
                      i           i

## Page 16

[No extractable text; scanned page or image]

## Page 17

P ( e ) = Pr( happens and  is decided) + Pr( happens and  is decided) =                1                     2                          2                     1
    = Pr(|  )Pr() + Pr(|   )Pr( )                2   1        1           1   2         2

                                                      c    c
                  P ( e ) =      Pr(|   )Pr( )                                                                                                               i       j                j            
                                                                                     i =1   j =1
                                                                                             j  i





                                           c    c
                  =    Pr(|   )Pr( )                                                                                     ij             i       j                j         
                                                                   i =1   j =1

                     ij              i   j
                                                                                                                                                                                              i                   ii

## Page 18

R1,…, Rc


                                   x(1)                                                                c    c
            R2                  =    Pr(|   )Pr( )                                                                                                                     ij             i       j                j                      R3      
                                                                                                    i =1   j =1
                                                                                               c        R1
                         R d = R  R ...  R =  R                                                              1      2      C                 i
x(0)                                                                                                                                             i =1
                         R  R =                                                                                                   i            j


                                       x         i


                                                          c
               C (| x )    Pr( x )                                                                          i                           ij              j                           =j 1

## Page 19

[No extractable text; scanned page or image]

## Page 20

[No extractable text; scanned page or image]

## Page 21

i

                   c    c                                      c    c                      
       =    Pr(|   )Pr( ) =           f ( x |  ) d x  Pr( ) =                                              ij             i       j                j                            ij                                 j                           j                                                                                      
                             i =1   j =1                                                         i =1   j =1    xRi             
                   c          c
       =     f ( x |  )Pr( ) d x =                                                         ij                   j                j        Bayes
                             i =1 xR   j =1theorem                            i
                   c          c
       =     Pr( | x ) f ( x ) dx                                                         ij              j       
                             i =1 xR   j =1                                         i

                               Risk associated class i

          
                      ≠


                                            c                           c                                                                         N 1                                           R = x      Pr( | x )   Pr( | x ), k    i                              i                                        ij              j                     kj              j                           
                                                                     j =1                                       j =1                                                                                                              

## Page 22

  = arg min C  x                                             MRB                (     j   )                                                                                                                                          j



c


                 C  x =  Pr  x +  Pr  x                                     (  1   )     11    (  1   )     12    (  2   )
                 C  x =  Pr  x +  Pr  x                                     (  2   )     21    (  1   )     22    (  2   )


                            Pr                                           x                                                                                     1                                       −                                                   1                                         (                                                )                                                                  12                                                                          22                                         =                                                                                                                 −                       P r                                            x                          2                                                                  21                                                  2                                         (                                                )                                                                                                                         11 


                                                x

## Page 23

Pr (1 x )
                                                 Pr (2 x )




        





                              i =  j
                     Pr(e) if ij =                  i   j                           

                  c                                               c
C  x =  Pr  x = Pr  x + Pr  x     MBR criterion                                                                                                                                 j   )   (    i   )                                       ij    (     j   )         (    i   )       (                                                                becomes MAP                            j =1                                                                       j =1
                                                                                                        j  i
      = Pr                      x                +                      1 − Pr                                         x                                                                     x                                             i                                                                                       i                                                                                                                                                  i                   (                         )                                       (                             = − (− ) Pr (                                                                           )                               (                                              ) )

## Page 24

Costs arranged into
                                                                   a c × c matrix

                                       C                                                                                 (                         1 x )
                                   PrPr                                                   (               1 x )   ( 1 x )
                                       C                                                                                 (                         2 x )
Pr                               ˆMRB          ˆMAP     Pr (               2 x )   ( 2 x )
                       


                                   PrPr                                                   (               c x )   ( c x )
                                       C                                                                                 (                         c x )

## Page 25

Pr (i )





            x
p ( n )      ~
                       x


            D/A

                                       x ( n ) = A p ( n − n0 ) + w( n )           DSP        A/D                    : No target                                                                            1
                           AI             : Target is present                                                                            2

## Page 26

P   Pr(decide  when  ) = Pr(    |  ) =    f    ( x |  ) dx D                    2            2           2     2                                                                x 2        2                                            
                                                 R2

 P    Pr(decide  when  ) = Pr(    |  ) =    f    ( x |  ) dx  FA                    2           1           2    1                                                                 x 1       1                                            
                                                 R2




           R = arg max P                         2             D
                     R2
                       subject to P                                           FA

## Page 27

f    ( x |  )
                                                                                                           2                                  x                                                                                       2      
                                                                             f    ( x | )                                                                           x 1        1

             P  =        f    ( x | ) dx =                         FA                                           x 1        1                           
                                    xR2
           

                                                                           
( R     , ) = P                                              f                                           ( x |                                                                                 f                                                                       ( x |                                                    ) d x −                                                                               ) d x −    1          D         − ( PFA                                                         2                                                                                         1                                              x 2                                                                              x 1               − ) =                                                                                                                                   
                                       xR2                                                                                           xR2                    
                    x 2        2         x 1        1 )     =    ( f    ( x |  ) −  f    ( x | ) dx + 
            xR2

                                R2

                                     2                                                                   f    ( x |  )
                                                                                              2 f     ( x |              ) −  f                        ( x |                                )  0                       x                                                                              2                2                                  1  x 2                       x 1
                                                                   f                                                             ( x |                                                                     ) 1                                                                             1                                                                  x 1
    

         P            f    ( x | ) dx                   FA                                             x 1        1                            
                                      xR2

## Page 28

[No extractable text; scanned page or image]

## Page 29

[No extractable text; scanned page or image]

## Page 30

R1           

             =  C                                x                                                         x                                     1                                                                    2                              (                                    )                                             f ( x ) dx +  C (                                                               )                   R1                   R2              f ( x ) dx
                                              f                                     ( x                                            ) +                                                                         f                                                                 ( x                                                                        )                                                 dx +                        11                 Pr (1 )                                                1                                                        12                                      Pr (2 )                                                                                 2                                       x 1                                                                       x 2                  (                                                                          )        = R1
                                             f                                    ( x                                            ) +                                                                         f                                                                 ( x                                                                        )                                                 dx =                        21                 Pr (1 )                                                1                                                        22                                      Pr (2 )                                                                                 2                                      x 1                                                                      x 2                  (                                                                          )        + R2
                                   Pr (1 )        = 1 − Pr (2 )                                =                             =  + ( −  )     f    (x  ) dx +                                     22      12     22                                                         R1         f   ( x ) d x = 1 −     f   ( x ) d x                                x 2       2                                         x 1       1      R1          x 1       1         R2                                  

              −                   −                                                  f                                              ( x                                        −                                                                                           f                                                                                ( x                                                                                       ) dx+ Pr (1 )                11                       2 2              + (21                                                           1                                                    ) dx − (12                                                                                                  2                                                 x 1                                                                                        x 2                                                                                            )                                       11 ) R2                                                                              22 ) R1           (


                                                    R1    R2
                          
                                                      Pr 

              =  + ( −  )     f    (x  ) dx                   mini-max      22      12     22                                                         x 2       2                                    R1

## Page 31

                                           R1, R2 are chosen in such a way that
                                              risk does not depend on Pr(1)




Given regions R1, R2 that
minimizes risk, varies
linearly with Pr(1)



                                                                                     Pr(1)

               for a given Pr(1) and                                                      Minimum Bayesian risk as
                    regions R1, R2 that minimize risk                                                                     a function of Pr(1)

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

p ( x |                             , C                i         ) =     ( μ i                                                  i )



        g ( x ) = −C  x                            i           (    i   )

        g ( x ) = Pr  x                           i          (    i   )

        g                           i              ( x ) = f ( x | i )

   g i ( x )  g j ( x )  j    i

## Page 36

( x −) 2                           1   ( x ) =              1  exp −                                             2 xf                  2          2                           2      (          )

= E x                   2                    2 = E  x −                   (       )                        

## Page 37

T        d                         d                                            d  dx      μ = E x     C = E  x − μ  x − μ                               (      )(      )                                           



                   x

                1                                                    T   −1                                              1         f ( x ) =           exp −  x −  C  x −           x               d /2     1/2          2 (      )      (      )                                     (                           )            2  C                 (    )

## Page 38

[No extractable text; scanned page or image]

## Page 39

d  k            T         k   A         z = A x 


μ = E z = E A T x = A T E x = A T μ  z                        x



                              T
C = E  z − μ   z − μ   =   z       (        z )(        z )                    

                                             T
   = E A T x − A T μ  A T x − A T μ    =          (                x )(                x )                               
   = E A                      T             T x − μ   x − μ  A = A T C A              (       x )(       x )                x                         

## Page 40

Cu = u                                                                              i          i    i
           C
                 C = UΛU T

                U = u , u  ,.., u    UU T = I                                           1   2      d 


                 Λ = diag (,    ,...,  )                                                         1   2       d

                                    x

A = UΛ −1/2    Λ −1/2 = diag 1 , 2 ,..., d                                    (                      )
also
A = UΛ −1/2 U T

## Page 41




C

## Page 42

  1        2

## Page 43

3


 2


 1


 0


-1


-2


-3
2

   1

      0

           -1                                              1                                                         0.5
                                        0                                0 5

## Page 44

1                                                     T    −1              d              1g  ( x ) = ln f ( x                       = −                             x − μ                        C                                       x − μ                                         −                                                                         ln C   i                                        i                    ) + ln Pr (i )                                                                                                     i )                                                                                                                 i   (                                                                                                                                      i )                                                                                                                                                                                          i                                                        + ln Pr (i )                                              2 (                                                                                2                                                              ln ( 2) − 2


                    g ( x ) = g ( x )                                                                  i                   j


                                                                                                              (x2   )                                                       Pr (x1   )               Pr





                                                                                   x1
                              x0

## Page 45

[No extractable text; scanned page or image]

## Page 46

[No extractable text; scanned page or image]

## Page 47

g ( x ) = g ( x )     i                   j
− 1 x T C −1x + μ T C −1x −                                 1 μ T C −1μ −                                                  1 ln C + lnPr    2           i                 i       i        2     i       i        i    2            i          (    i )
+ 1 x T C −1x − μ T C −1x +                                  1 μ T C −1μ +                                                     1 ln C − lnPr  = 0   2            j                  j        j        2      j        j        j    2             j          (     j )


  T   1    −1    1    −1          T   −1      T    −1x  C  − C   x + μ C  − μ C   x   ( 2      j      2      i  )     (    i       i               j        j  )
                  C      Pr    1   T   −1      1   T    −1       1             i           (    i )− μ C μ + μ C  μ −  ln    + ln      = 0   2     i       i        i    2      j        j        j    2
                  C      Pr                                                                                       j          (     j )

x T Ax + v T x + e = 0

## Page 48

f(x|)f(x|)





 f(x|)                                              f(x|)





 f(x|)                                              f(x|)

## Page 49

[No extractable text; scanned page or image]

## Page 50

x1
x0

## Page 51

g   ( x ) = ln f ( x                       =    i                                        i                    ) + ln Pr (i )

                                                      1= − 1     x − μ                   − d                               ln ( 2) −                           i )T        C −1 ( x − μ i )                                          ln C + ln Pr (i )     2 (                                       2                                                      2

   Mahalanobis distance between x and i



                                            Pr                                 T                                                               (                                                                                                                                       j )                   −1        T    −1       T    −1  μ − μ  C  x = μ C  μ − μ C  μ  + 2ln   (     j          i )           (    i               i           j               j )                                            Pr (i )
 w T x + w = 0               0

## Page 52

[No extractable text; scanned page or image]

## Page 53

f(x|)                                                     f(x|)





f(x|)                                                     f(x|)

## Page 54

f(x|)                                                f(x|)

## Page 55

C = diag 2 ,...,2                                               (  1        d )


                                              2
                              d   x −                                                                   j          ij )                          1     (g   i  ( x ) = lnPr (i )    2             2     −                                                               j =1                j

              C = 2 I

                 1             2
 g             −                    x − μ      i    ( x ) = lnPr (i )                                                                           i                                2                2


             1             2
    g ( x ) = −     x − μ                i               2                i            2

               Euclidean distance between x and i

## Page 56

[No extractable text; scanned page or image]

## Page 57

h ( x ) = h ( x ) − h ( x ) = 0  w T x − x  = 0                    i                 j                       (       0 )



                −1    w = C  μ − μ                  (    i           j )

                                           ln                                      − ln                                                   Pr                                                                           (                                        Pr (i ) )                                                                        (                                                                    (                                                                                                                           j ) )     x =                1 μ + μ  −          T       μ − μ           0    2 (    i           j )                 −1       (    i           j )                              μ − μ  C  μ − μ                                                   (   i       j )       (   i       j )

## Page 58

 x1 
x                                                    x =    :                                 
                                                            x                                d 

            p = Pr x = 1  = 1 − Pr x = 0                                          i       (   i        1 )          (   i         1 )
            q = Pr x = 1  = 1 − Pr x = 0                                         i       (   i        2 )          (   i         2 )




                                   d                    d
                                                                         xi           1− xi
                    f             x                 =                         Pr                            x                                       =                                   p                                       1 − p                                                                                i                                                                                                                 i )  (                                                                                                                                       i )                   (                           1 )                                     (                                                 1 )                      (
                                                             i =1                                 i =1
                                   d                     d
                                                                          xi          1− xi
                    f             x                 =                         Pr                            x                                        =                                   q                                        1 − q                                                                                 i                                                                                                                 i )  (                                                                                                                                       i )                   (                            2 )                                     (                                                 2 )                      (
                                                              i =1                                  i =1

## Page 59

x



                       1
   h ( x )  ln Pr( x ) − ln Pr( x )   0                         1                 2
                       2




           d                          Pr                       pi                 1− pi           (  1 )h ( x ) =    x ln  + 1 − x  ln    + ln                              i    qi                       (           i )    1− qi )    (                                 i =1                         Pr (                                                           2 )

## Page 60

fx(x |i) and Pr(i).





                  fx(x |i)
                                                    i

              i

                 1           1          T   −1       f  ( x |             , θ             ) =                               x − μ                          C                                         x − μ x                  i                         i                                                                                                            i )                                                                                                                         i  (                        exp  −   (                                                                                                                                             i )                            d / 2      1/ 2
                            2                                   ( 2)  C i

## Page 61

fx(x|i)

## Page 62

1
   D1 =          x1,1 , x 2,1 ,..., x N c1 ,1                        f ( x | , θ )                                           x       1  1ˆ                                      1ˆθ

2
  D2 =        x1,2 , x 2,2 ,..., x N c2 ,2                        f x ( x | 2 , θ2ˆ                                   2ˆθ                  )



c
                                               ˆ                             ˆ       f                                      ( x |                                                             , θ                                                 ) Dc =        x1, c , x 2, c ,..., x N c , c                                           x                                                         c                                                              c                  θ                                        c





                             

## Page 63

xk,iDi


                       N                                                                 ci
                             | θ                                    f                                 ( x                                                                | θ                                          )             f ( Di                                          i )                                    x                                              k , i                                                                                     i       =
                                  k =1



ˆθ                                           | θ                                                                                            | θ   i , ML    = arg max  f ( Di                                                            i )                   = arg max  ln f ( Di                                                                                                                        i )
                θ i                          θ i



                                                            | θ                      = 0                   ln f ( Di                                                                      i )                     θi

## Page 64

fx(xk,i| i)

                                                                  Di



                                                           

    f(Di|i)                                                                   xk,i Di

                                                         N ci
                                                                                    f x (                                                 x k , i | i )                                                              f ( Di | i ) =
                                                                                      k =1                                          ML



ln f(Di|i)

## Page 65

xk,i

                                                                               ˆ                l                                         θ l , i





                        1  L                         ˆ                ˆ            B θ  = θ      θ                                                       i                                   l , i          −                      L                                                                                 l =1

## Page 66

2
        1  L      1  L           ˆ              ˆ            ˆvar  =    −                i              l , i                s , i               L       L                               l =1               s =1    

## Page 67

[No extractable text; scanned page or image]

## Page 68

f ( x | , θ    ) x             i ,ˆi ML

## Page 69

i                       Ci



                                    N
                         1          ci
                μˆ   =       x                                                           i , ML                   k                             N                                                  ci  k =1


                                        i
Ci

                 N                         N
          1          ci                1          ci                              T                             ˆ   μˆ       =               x                                   − μˆ                                             x                                           − μˆ             i , ML                                k   Ci , ML =                                                                        k                                                                                          k                                                                                                                               i , ML )(                                                                                                                                                           i , ML )                    x(       N              N                      ci  k =1                                ci  k =1

## Page 70

x 

                N i    d
                                     xk , j           1− xk , j f ( D | , p ) =       p    (1 − p )  x                                 k             k    
                                     j =1  k =1
p = p ,..., p       1       d 

## Page 71

D =                                        x                                                                                    , y                                                                                                 , y                                                                                                                     , y                                                                       1                                                                           1 )                                                                                           , ( x 2                                                                                       2 )                                                                                                        ,    , ( x N                                         (                                                                              N )
S                | y         =                   = S  k  = x i                          i                        k    N k                                            k

               N                                          k            1                  ˆ                =        μˆ                            =       x             Pr (k )                                                         k                              N         N                                                                   k xS k


                   ˆ    1                           x − μˆ                                 x − μˆ         C k =          (                   T                                                            k )(                                                                         k )                         N                                           k xS k



                          1    c                            ˆ             ˆ            C =    N k C k                               N  k =1

## Page 72

[No extractable text; scanned page or image]

## Page 73

[No extractable text; scanned page or image]

## Page 74

[No extractable text; scanned page or image]

## Page 75

[No extractable text; scanned page or image]

## Page 76

ˆ          ˆ           ˆ                    + (1 − ) C     0,1      C k (       ) = C k


 ˆ                 ˆ               2                             2   1     ˆ               ) +                          )C k (  ,  ) = (1 − ) C k (                                   ˆ I       ˆ =  Tr C k (                                                                                                                   d           

## Page 77

[No extractable text; scanned page or image]

## Page 78

d
       f ( x | )         f ( x   | )                                                      j     =
                                      j =1




                            d
g                     log f ( x                                                              |                                          )   i  ( x ) = ln Pr (i )                                                                          j                                                                                   i       +
                                                 j =1

## Page 79

1− x j                    x jf ( x          |           ) = p             1 − p                                                                            0,1                                                                                                                                       j                  i                            x  0,1    pij                               ij  (                                                  ij )




                              d
                                                         g              +     x                          log p                         +                             1 − x                                         log                                      1 − p       i    ( x ) = ln Pr (i )                                                                  j                                                                                 ij                                            (                                                                                                       j )                                                         (                                                                                                                                  ij )                                      
                                                     j =1

## Page 80

[No extractable text; scanned page or image]

## Page 81

x
   f  x   N ,   2     x (     1 )      (  1     )
   f  x   N ,   2     x (     2 )      (  2     )

             ’





Pr   (   x  '   2 )
Pr   (   x  '   1 )
Pr   (   x  '   2 )
Pr   (   x  '   1 )

## Page 82

[No extractable text; scanned page or image]

## Page 83

x
p ( n )      ~
                   x


             D/A

                                       x ( n ) = A p ( n − n0 ) + w( n )            DSP         A/D


                        DSP

## Page 84

f ( x |          )                             f ( x |                                            )                         +         1                                                2
                         P                                                            dx                                     D                              = Pr ( x  '| 2 )                                          =     f ( x | 2 )                                            
                                                  '

                       ’              1           2                      x
                   




f ( x |          )                             f ( x |                                            )         1                                                2

                       P                                          FA                             = Pr ( x  '| 1 )


                       ’             1           2                      x
                   

## Page 85

f ( x |                                        )                               f ( x |                                                                            )                                            1                                                                                     2
 P   P   = Pr ( x  '| 2 )

                                               1       ’  2                                                                   x
                                    




                                      f ( x |                                          )                             f ( x |                                                                            )                                             1                                                                                    2
P R  = Pr ( x  '| 1 )


                                                          ’                                               1           2                      x
                                    

## Page 86

Pr ( x  '   2 )





                                                           D’=3


                                                                D’=2


                                                                       D’=1



                                                                                 D’=0
   − 
D ' =    2     1
   
                                                                         Pr ( x  '   1 )

## Page 87

d > 1


                      d                   μ              μ                                (                                                                         j )                       (                                                    i ) k D ,   =       −        k      (    i        j )                                            k =1 (                                                     i ) k    (                                                                         j )                                                k





                                    T                                         −1D  x ,   =    x −   C  x −                                                                     j )         j  (              j ) M (             i        j )  (
                        xi

## Page 88

              

## Page 89

              





  R = Pr x  R   TP / (TP + FN )            (       2    2 )

  S = Pr x  R   TN / (TN + FP )           (       1   1 )

  P = Pr  x  R   TP / (TP + FP )            (  2         2 )                                             2 P  R
                                F   =                                                                                  score
                                     P + R

A = Pr  S + Pr  R  TP + TN  TP + TN + FP + FN = 1 − P        (  1 )        (  2 )     (          ) (                        )          e

## Page 90

[No extractable text; scanned page or image]

## Page 91

Precision                    Sensitivity


                     Pr x  R       Pr  x  R                                (        2    2 )          (  2         2 )
Pr x  R       Pr  x  R   (       1   1 )           (  1        1 )

              Specificity





   
       y 

## Page 92

Pr                       + sick                                   Pr ( sick )                                     (                                              )Pr sick + =   (        )
            Pr            + healthy                                 + sick                                                Pr ( sick )                    (                                 )                         Pr ( healthy ) + Pr (                                                                )

## Page 93

TEST

                                                                                         Pr( − | healthy )                                                           ‒ ‒ ‒ ‒ ‒ + ‒ ‒ ‒ ‒



                                   TEST

                                                           + ‒ + + + + + + + ‒      Pr( + | sick )




                                   TEST

                                                                                          Pr( sick | + )                                                              +

## Page 94

[No extractable text; scanned page or image]

## Page 95

[No extractable text; scanned page or image]

## Page 96

Pr                       + sick                                   Pr ( sick )                                     (                                              )Pr sick + =                                    = 0.062   (        )
            Pr            + healthy                                 + sick                                                Pr ( sick )                    (                                 )                         Pr ( healthy ) + Pr (                                                                )



                                      ‒

## Page 97

Pr                             +                                            sick , +                                                         2                                              Pr ( sick | +1 )                                               (                                                                    1 )Pr sick + , +  =                                                =   (         1    2 )
                Pr                +                       healthy , +                                      + Pr                                          +                                                               sick , +                                2                                 Pr ( healthy | +1 )                                                                                  2                                                              Pr ( sick | +1 )                         (                                               1 )                                                                     (                                                                                             1 )
                               Pr                            +                                           sick                                                       2                                          Pr ( sick | +1 )                                             (                                                       )           =                                           = 0.82
                Pr                +                       healthy                                    + Pr                                        +                                                            sick                                2                              Pr ( healthy | +1 )                                                                              2                                                         Pr ( sick | +1 )                         (                                       )                                                                 (                                                                            )

## Page 98

TP
                   P =
                       TP + FP
                         TP
                   R =
                       TP + FN





 '


'

## Page 99

TP
                                           P =
                                               TP + FP
                                                 TP
                                           R =
                                               TP + FN
                   Probability


                 '


                                      



               

## Page 100

2                 


2






## Page 101

                                        

## Page 102

[No extractable text; scanned page or image]
