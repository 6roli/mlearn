# T3_FeatureSelection_apuntes.pdf

## Page 1

[No extractable text; scanned page or image]

## Page 2

[No extractable text; scanned page or image]

## Page 3

∈ ᵈ
o m n u e e s  e t r  s a e t e r i i g   i f r    n  .

l o t e         o p t t  o o ≤  i l  e a i r

                                     i g l r      f  e
 = I   . s  d #    t  m  y e

 a o r d c  n :
  -  x

## Page 4

[No extractable text; scanned page or image]

## Page 5








## Page 6



## Page 7





## Page 8

[No extractable text; scanned page or image]

## Page 9

d f   ( x |                          ; C )         i = 1,2    x   x                   i          )  N ( μ i
Pr() = Pr( )      1            2

## Page 10

1               2          Pr( e ) =         exp( −u  / 2) du                    r /2                2
                              T
              − μ                        − μ          r 2 = ( μ1                              2 )              C −1 ( μ1                                                  2 )



     2   0       0           1
                                                                       2                                                   d               2                                                    μ i ,1 − μ i ,2      0        0               2                 2                                r =C =                                                                                                                   i =1  i    
                        
     0   0                                       2                               d                             

                          

## Page 11

[No extractable text; scanned page or image]

## Page 12

2z



x    d                                                                                             Decision    i                                                                                                boundary
      v T 
z =   m x    2   i     T     i                                                                                                  1z     v       n 

## Page 13

[No extractable text; scanned page or image]

## Page 14

[No extractable text; scanned page or image]

## Page 15

T                             d          d '     T       d ' dz = W  x − α      x      , z       , W         d '  d  k         (  k     )





   



   

## Page 16

D =    x            , x                ,..., x                  x    d             1             2                N 




       x  Wz + α               k           k




         N
                                    2
   J =       + α − x                         k            k  2   Wz
             k =1

## Page 17

1  N
             m =  =     xz  = W T        x         − m                                                                   k           (                     )  k                  k                                  N                                                            k =1
          W = w  w    w                                        1      2            d ' 


         Sw =  w                                              j           j      j

             N
                                         T
      S =    x − m  x − m                   (  k     )(  k      )    
                   k =1

## Page 18

[No extractable text; scanned page or image]

## Page 19

x2                                                  x2

                                               w1
                               w2

              x1                                                 x1





                                                    z2

                                                                          z1

## Page 20

N
                                2
J =   Wz + m − x   =                   k             k  2 
       k =1
   N
=    z T W T Wz + z T W T m − z T W T x + m T Wz + m T m − m T x − x T Wy − x T m + x T x            k            k      k               k         k               k                       k      k       k      k         k   k )  (
    k =1

   J = 2 W T Wz                         = 0                          k             + 2 W T ( m − x k )   y k
                 −1
z  =  W T W                 − m )  k      W T ( x k      (               )



                          N
                                                             −1                                             T         T                 J = −                                    T                 W W                                           − m )                                 (  k                    W  ( x k                       − m ) W (                                                          )         x
                                      k =1





                                         T                                          W = U V                                      =                                 
                                 0

## Page 21

−1                                     −1              −1                       T                    T                      T               T
W W T W W T = U V T V  U T U V T  V  U T = U V T V V T  V  U T =   (        )                                (                  )                       (            )
                          −1                                       −1                              −1       T             T               T            T          T               T               T        T
= U  V T V − T   V −1 V  U T = U  V T V   V T V  U T = U    U T =                 (      )                                (      )                       (      )
                           −1
                        T       −2            T           −2         U TL = U                                    U                                                                  =                                  0  U =  U L                                                       0    T              0                       0  U = U                                                                             R  
  0      0           0                0              U R 
        I         U TL                I  0   U TL          T     U                     U                                        = U                                 U=  U L                     =  U L                                                                         L                  I  0    T             R                                               R          T            0     U             0  0 U             L                 R                       R 




                                  N
                                                      T       T                           U                                          x                                        − m )                        J = −    (  k                            − m ) U L                                                              L (                                                                                    k           x
                                                  k =1

                          





                                        N
                                                             T       T                                             − m )          W = argmax    ( x k                                − m ) WW  ( x k                        W 
                                                           k =1

## Page 22

N
                               T       T                           − m ) =W = arg max    ( x k               − m ) WW  ( x k       W 
                     k =1
                 N            T       T            = arg max tr                 x                                  =                                   k                 − m ) WW  ( x k                    (                              − m )        W                   k =1                            
                 N     T                       T      = arg max tr                    x                                   =                                         k                    − m )( x k                 W  (                           − m ) W        W                   k =1                            
                    T  N                        T      = arg max tr                    x                                   =                                         k                    − m )( x k                 W      (                           − m ) W        W                          k =1                        
                                                   d 
  = arg max tr W T SW = arg max  w T Sw                                                                                                      i          i                   (          )       W                       W 
                                                                                          i =1



            w T w = E                                                           i       i


                   d     T           d               T      W = arg max   w Sw +   E − w w                                                           i         i                                                                                                           i (               i      i )                           W                    i =1                           i =1                

## Page 23

Sw =  w                                                               i          i       i





                  d                 d                     d 
        w T Sw =  w T w = E                                            i         i                   i     i       i                        i           
                               i =1                           i =1                                 i =1




                 z                       − m )                               k                = W T ( x k




        N                      N
                                   2               T                           2J   =      Wz            + m − x                    =                                           =  min                      k             WW  ( x k                                − m ) + m − x k                                    k  2                                                                                2            
           k =1                               k =1
        N                                             d                                            2
   =            I − WW T                   x                        =... =                                     − m )                                      k                                                                                                                i                       )(   (                                                         2
           k =1                                                                          i = d ' +1

## Page 24

[No extractable text; scanned page or image]

## Page 25

×           ×                  ×




             x = Wz + m

## Page 26

( x − m )T S −1 ( x − m ) = K
               ( x − m )T W  −1 W T ( x − m ) = K

                                                    z
                             z T  −1 z = K
                   z12     z 22         z d2                +    + ... +    = 1                  Ki
          K 1  K 2    K d



                                            2x
                                                                                                    1  2z                           w 2         w

 2
                    x = Wz + m                       1z
         1                 m

                                                                                   1x

## Page 27

[No extractable text; scanned page or image]

## Page 28

10                                                                        10

                            8                                                                         8

                            6                                                                         6

                            4                                                                         4

                            2                                                                         2

                            0                                                                        0

                                   -2                                                                                           -2

                                   -4                                                                                           -4

                                   -6 K                                                                                        -6( x − m )T S −1 ( x − m ) =

                                   -8                                                                                           -8

                               -10                                                                                   -10
                                                  -5           0           5          10          15                                -5          0           5          10          15


                                                              10

                                                               8

                                                               6

                                                              4

                                                               2

                                                               0

                                                                              -2

                                                                              -4

                                                                              -6

                                                                              -8

                                                                       -10
                                                                                             -5          0           5          10          15

## Page 29

[No extractable text; scanned page or image]

## Page 30

[No extractable text; scanned page or image]

## Page 31

[No extractable text; scanned page or image]

## Page 32

[No extractable text; scanned page or image]

## Page 33

10                                                                               10

 8                                                                                8
                w                             w
 6                                                                                6

 4                                                                                4

 2                                                                                2

 0                                                                                0

 -2                                                                                                   -2

 -4                                                                                                   -4

 -6                                                                                                   -6

 -8                                                                                                   -8

-10                                                                                           -10
                -5          0           5          10          15                                         -5          0           5          10          15

## Page 34

[No extractable text; scanned page or image]

## Page 35

1
m =      x                   Average of vectors of the class i     i      N                   i xDi
    1           1   c
m =         x =    N m     Average of all data                                                                     i      i         N x D1 ,..., Dc    N   i =1

                                    T
S  =           ( x − m )( x − m )       Dispersion matrix of all data  T   
       x D1 ,..., Dc 

## Page 36

10

  8

  6

  4
                   m1
  2
  0             m

 -2
 -4                    m2

 -6

 -8

-10
   -6        -4        -2      0       2      4      6      8      10

## Page 37

T
S  =           ( x − m )( x − m )  =  T   
       x D1,..., Dc 

          c
              + m                            + m                               − m )T  =  =         ( x − m i                                                           i                  − m )( x − m i                                                                                                        i  
              i =1 xDi

          c                                           c
                 x − m                                       − m )T  =  =         ( x − m i )(                                                                    i )T                       +         ( m i                                 − m )( m i         
              i =1 xDi                                                        i =1 xDi

          c             c
  =   S         +  N          m                                  + S          C , i                                                 i (                                                           i                  − m )( m i                         − m )T = S C                                                        B    
              i =1                  i =1

## Page 38

T                    d          d '     T       d ' dz = W x     x       , z       , W          d '  d  k             k



                S → W T S W                        C          C
                S → W T S W                          B          B





                                                               1/2
                      V = V S  K d /2                                                     d
( x − m )T S −1 ( x − m ) = K              1       d /2                         d even
                                                  ( d / 2)!                                                                                    V =                                               d   
                                2 d   d −1 !                                   (  2 )      ( d −1)/2                          d odd
                                                                 d !

## Page 39

1/ 2
         W T S W                            C



                                                     1/ 2
         W T S W                               B


            W T S W                                         B
       W = arg max
                                         T                   W W S W                                     C

    W = w  w    w                     1      2            d ' 

             S w =  S w                      B      j            j  C      j



                                           −1    S W = S W      S S W = W         B       C                   C  B


## Page 40

d '        W T S W
                            B   =                                                                                                           i                           T    =        W S          W                      i =1                         C


                                ≤





rank S −1S   min rank (S −1 ), rank (S  )      (  C  B )        (        C           B  )
                              = d    min ( d , c − 1)rank ( S B )         min ( d , c − 1) and rank ( S C )

## Page 41

[No extractable text; scanned page or image]

## Page 42

−

## Page 43

fx(x |1)
                fx(x |2)
                                  fx(x |3)

## Page 44

μ = W T m              i = 1,..., c    i                      i
     1     TC =  W S W    i            C , i
   N                  i

## Page 45

[No extractable text; scanned page or image]

## Page 46

[No extractable text; scanned page or image]

## Page 47

[No extractable text; scanned page or image]

## Page 48

z1



z2



z3

## Page 49

[No extractable text; scanned page or image]

## Page 50

[No extractable text; scanned page or image]
