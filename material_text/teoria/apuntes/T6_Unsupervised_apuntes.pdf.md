# T6_Unsupervised_apuntes.pdf

## Page 1

[No extractable text; scanned page or image]

## Page 2

[No extractable text; scanned page or image]

## Page 3

[No extractable text; scanned page or image]

## Page 4

[No extractable text; scanned page or image]

## Page 5

[No extractable text; scanned page or image]

## Page 6

Solution with

                                                5 clusters





                                                                         sol. with 2  Clusters




 No labels todos  los
grupos no tienen

 color

## Page 7

[No extractable text; scanned page or image]

## Page 8

②
            

## Page 9

Suponed problem with ⇐ a   wa, Wa                                                       Vector nuevo  donde se añade la distancia

        ½                            de sample a Mii

                     Wr            1 '¿=   di.mn

                                                                  di, min

                                          ×,
 MM                                                    Xi, 1

                                                 ✗ ir


  mn

## Page 10

[No extractable text; scanned page or image]

## Page 11

[No extractable text; scanned page or image]

## Page 12

[No extractable text; scanned page or image]

## Page 13

c

                              Pr       j = 1,..., c                                           (     j )


                                                f     x ,                                                                                                              j       j                                                x j ,   j (          )


                          =  ,...,                                                1        c 

## Page 14

c
f   x           f     x  ,   Pr                                                               j       j                                                                                        j )                                   )   ( x  (    ) =  x j ,  j (
                            j =1

                                            



f   x θ         f            x θ         ) x  (                 x  (                             )'       =                           1,...,  c 

## Page 15

1 − 0 = Pr (                                               x = 0 0 )
P              (bit = 0)  0  = Pr (0 )                                              x = 0

                1 − 1 = Pr (                             x = 0 1 )
                             0 = Pr ( x = 1 0 )
P              (bit = 1) 1  = Pr (1 )                                           x = 1
                 1 = Pr (                                           x = 1 1 )

                       0               θ =                                                             1 


                                      1− x                   1− x
     Pr x  = P  x 1 −    + Px 1 −           (    )     0  0  (      0 )        1 1  (      1 )

## Page 16

, x                                               ,..., x           D = x1                                         2                                                 n 

                         n                           n
         f  D θ =      f  x θ         l      ln f  x θ                                                             x (  k   )                              x (  k   )   =       D (     ) 
                           k =1                            k =1

                                   c
               f  x θ          f  x  , θ  Pr                                     x                                              k       j       j                                                                                                            j )                                 (                                             )   (                x (  k   ) =
                                                       j =1

                     i j


          n
                       ˆ                     ˆ  l =   Pr  x  , θ   ln f  x , θ  = 0      i = 1,..., c                                    i    k                                                   k       i      i                               θ i      x  θ i     (                         )                                     (                                                )
          k =1

## Page 17

n    1
  l =          f  x θ                            θ i  x (  k   )  θ i            x             θ                       k           k =1  f x (                      )
          n    1          c                       
   =                               f  x  , θ  Pr( )                                       x                                                  k       j       j                                                                                                                  j                                      (                                                )          θ i            x             θ                                                             j =1                       k           k =1  f x (                      )                                                      
          n    1
   =            f  x , θ  Pr()                            θ i (  x (  k       i      i )            i  )             x             θ                       k           k =1  f x (                      )
          n   Pr()
   =                        i     f  x , θ  =                            θ i  x (  k       i      i )             x             θ                       k           k =1  f x (                      )

          n
   =   Pr  x  , θ   ln f  x , θ  = 0       i = 1,..., c                                    i    k   )   θ i      x (  k       i      i )      (
           k =1

## Page 18

ˆ   ˆ                                     f                       x                                                                   , θ                                     x                                               k                                                                                    i                                                                                           i                                   Pr (i )                                  (          )            ˆPr  x  , θˆ =                                  i    k           c              (          )
                                            ˆ   ˆ                                       f  x  , θ  Pr                                       x                                                 k       j       j                                                    (     j )                                            (                                                )
                                                            j =1



 n

                    i    k                                         k       i      i ˆPr ( x  , θˆ   ln f  x , θˆ  = 0    i = 1,..., c                 )                       θ i      x (                                        )
k =1


                   1  n                  ˆ                ˆ           ˆ                =                          Pr                                        x                                                            , θ             Pr (i )                                                                                     i                                                         k                                                (                                                 )                   n k =1

## Page 19

1      −1  d        1                                                             T   −1ln f     x                     , θ           =   ln C                                − μ                            C                                             x                                           − μ           k                          i                                                           i                   −   ln(2) −   ( x k                                                                                                                       i )                                                                                                                                   i  (                                                                                         k                                                                                                                                                         i )     x (                                 i )
              2        2        2

                       θ                                θ                                =                                 μ                                                                               , C               θ = ( θ1,...,                                                  c )                                                                                                           i                                                                                                                         i                                                        (                                                                                                                                 i )
                                            i = 1,..., c                    Pr i

## Page 20

n                                                  n
                                                                           1                ˆ                                           ˆ    −   Pr          x                   , θ                             ln f                    x                                                          ,                          =                                    Pr                                                     x                                                                              , θ                             C                                             x                                           − μ                                               = 0    i = 1,..., c                    i                 k                                         k                                                                         i                                                                                                               i                                                                          k                                                                                                                                     i  (                                                                                          k                                                                                                                                                            i )                               x (                                                                                 i )                     i                     (                 )                                                   (                                                              )
k =1                                                      k =1

                 Ci

                                                     Pr                                                                           x                                                            x           Pr                     x                                 , μˆ                   x                                                                                                             , μˆ ( j )                                                                                                                                                                i                                                                                                        k                                                                                                                       k                                          i                               k                                                                           (                                                                                          )                  (                            )                                        k           k =1   nk =1                                                              n                              μˆ μˆ   =                                                                                                             i (        i                                                                  j + 1) =       n               n
                                                      Pr                                                                             x            Pr                      x                                   , μˆ                                                                                                               , μˆ ( j )                                                                                                                                                                   i                                                                                                          k                                              i                                 k                   (                                                                             (                                                                                            )                              )            k =1    k =1

## Page 21

ln f D θ     x (     )

## Page 22

1
                                                              1                       ˆ −                              1 2          1           T ˆ −                                                                    ˆ          C                    exp −                           x                          − μˆ                       C                                      x                                    − μˆ                                                   i                                                      k                                                                                                 i )                                                                                                              i  (                                                                           k                                                                                                                                    i )                                                  Pr (i )                                           2 (                                  (                                )
  ˆPr i x k , θˆ =   c           1     (          )
                                                                1                        ˆ     2                      T                           −1            1              ˆ −                                                    Pr           C j  exp − 2 (                           x k − μˆ  j )                        C j  (                                       x k − μˆ  j )                                                                         (                      j )                                                     ˆ                                   (                                 )                                          j =1





        n                                      n
       Pr                x                           , θ                x                                Pr                                                x                                                                        , θ                                       x                                      − μˆ                                               x                                            − μˆ                                i                         k                                  k                                                                                                      i                                                                    k                                                                               k                                                                                                                                         i )(                                                                                             k                                                                                                                                                                i )   ˆ           ˆ                     ˆ           ˆ                        T                         (                       )                                               (                                                  )(
        k =1                                        k =1                                  ˆμˆ =             C =    i       n                                                     i                   n
           ˆ           ˆ                               ˆ           ˆ        Pr  x  , θ                      Pr  x  , θ                                    i    k                                                                                 i    k      (          )            (          )
          k =1                                                     k =1
                        1  n                         ˆ                ˆ           ˆ                    =                               Pr                                               x                                                                      , θ                  Pr i                                                                                                   i                                                                   k                                                          (                                                        )                        n k =1

## Page 23

j = 1                                                               j = 2





                              j = 3                                                               j = 4





From Tommi Jaakkola, MIT AI Lab

## Page 24

j = 5                                                               j = 6





                              j = 7                                                               j = 8





From Tommi Jaakkola, MIT AI Lab

## Page 25

j = 9                                                               j = 10





                              j = 11                                                             j = 12





From Tommi Jaakkola, MIT AI Lab

## Page 26

c = arg min DL ( m )
        m
                       d                            m                        ˆDL ( m )  − ln f D θ    +    ln( n )                    x     m , ML                    (          )                       2

## Page 27

From Tommi Jaakkola, MIT AI Lab

## Page 28

xk
                                                                                             j,
θ = μ     C = 2 I   i           i                          i
                                                                                                                ˆPr (i )

                                         x                                                   , μˆ                            d                                  x                                                                       , μˆ                        j    i                                                k                                                                                     i )                                                                   k                  1  d e (                                                              e (                                                                                                                     j )       ˆ     Pr  x  , μˆ  =          (    i    k       i )  
                                   0             otherwise
            1  n              n                                                                                            i       ˆ                ˆ         =                  Pr                              x                                              , μˆ                        =     Pr i                                                              i                                           k                           (                                                                              i )                  n k =1             n
         1   n                   ˆ    μˆ =      Pr  x  , μˆ  x                 i                                                    i    k       i )   k         (        n                             i  k =1

## Page 29

[No extractable text; scanned page or image]

## Page 30

Initial centroids                                                   j = 1





 j = 2                                                                    j = 3

## Page 31

ˆPr xi    k , θˆ   (          )




                        c   n                  b
                         ˆ           ˆ      J           Pr  x  , θ  d  x  , μˆ            Fuzzy                                                               i    k                                                       e (    j       i )     =    (                                      )
                                     i =1 k =1



                          n                   b
                            ˆPr  x  , θˆ  x                                                                 i    k          k           (          )
         μˆ =  k =1                                     i       n                   b
                              ˆPr  x  , θˆ                                                                     i    k           (          )
                               k =1

## Page 32

iμˆ

                   n                   b
                      ˆPr  x  , θˆ  x                                                     i    k          k         (          )
μˆ  = arg max k =1                                                        kx    i                     n                   b
             x k         ˆPr  x  , θˆ                                                        i    k         (          )
                       k =1



                           ˆPr x  , θˆ                                                               i    k                            (          )

## Page 33

[No extractable text; scanned page or image]

## Page 34

[No extractable text; scanned page or image]

## Page 35

[No extractable text; scanned page or image]

## Page 36

[No extractable text; scanned page or image]

## Page 37

[No extractable text; scanned page or image]

## Page 38

[No extractable text; scanned page or image]

## Page 39

MSE

## Page 40

[No extractable text; scanned page or image]

## Page 41

1
a =      d x , x   i                                        i       j )      (   N                l x j l
    1
b =       d x , x   i                                          i       j )       (   N      m x j m
S  =        b        − a                                        , b   l                          i                                    i )            max ( ai                                                                   i )   (
      x i l
                                     

## Page 42

[No extractable text; scanned page or image]

## Page 43

[No extractable text; scanned page or image]

## Page 44

[No extractable text; scanned page or image]

## Page 45

[No extractable text; scanned page or image]

## Page 46

[No extractable text; scanned page or image]

## Page 47

[No extractable text; scanned page or image]

## Page 48

d ( x , x )  d                                                          i       j       o

do


                                                                       1
                         d                                   q                                                q                                    
   d ( x , x ) =     x n − x  n       q      i       j                                                       i          j  )                   (
                 n =1                 
                               T        2                            −1   d  ( x , x ) = x − x  Σ  x − x    M       i       j    (    i          j )      (    i          j )

## Page 49

typical intra-cluster distance < d  typical inter-clusters distance                                           0

## Page 50

, x                                     ,..., x        D = x1                                2                                        n 

                    D , D ,..., D                                                     1    2         c





                                              c
                                                           2
                     J =      x − m                                       e                                       i          
                                                                       i =1 xDi
•  mi                                                           Di

## Page 51

cn/c!

## Page 52

Je
                       Ji

         c                                             2          1
J =   J       J =    x − m    m =     x  e                  i                     i                               i                          i                                                    n             i =1                    xDi                                                                                                                    i xDi




  xˆ  D  xˆ  D                    i                        j
           xˆ − m                                                       j               xˆ − m i m = m +      m = m −            j             j                                       i             i
           n + 1             n − 1                                       j                                                    i
  n  n + 1         n  n − 1          j             j                                         i            i

## Page 53

2               2
J  =    x − m   + xˆ − m   =    j                                 j                           j  
       xD j

                                    2
                                                           2               xˆ − m                                                            j         n j                                                                        n j             2  =    x − m −       +     xˆ − m   = J +    xˆ − m                                      j                    n j +1 (               j )               j    n j +1                 j                 n                + 1                                                   j       xD j





                       2               2
J * =    x − m   − xˆ − m   =    i                                 i                           i  
       xDi

                                   2
                                                          2               xˆ − m  =                                               i         ni                          ni             2        x − m            +       −                                         ˆ − m                                = J                                   −                                           xˆ − m                                        ( x                                      i                                                                                                  i )                                                                                                                    i                                                                                                                                                   i                                         ni −1                                                                     ni −1                 n               − 1                                                  i       xDi

## Page 54

2               2     n n     i   xˆ − m          j  xˆ − mn −1                 i       n +1                  j  i                                                  j

## Page 55

update mi

## Page 56

[No extractable text; scanned page or image]

## Page 57

[No extractable text; scanned page or image]

## Page 58



          min_samp          



min_samp=4





                     

## Page 59



          min_samp          



min_samp=4





                     

## Page 60

[No extractable text; scanned page or image]

## Page 61

[No extractable text; scanned page or image]

## Page 62



## Page 63

[No extractable text; scanned page or image]

## Page 64




=                      =                     = 

## Page 65







−

## Page 66

min_samp

## Page 67

 max ( x ),( x  ), d ( x , x )   x  x                         i               j              i       j          i           jd    ( x , x ) =  reach      i       j   
                       0             x = x                                                                                                                      i           j                       

## Page 68

[No extractable text; scanned page or image]

## Page 69



## Page 70

1/d
=


## Page 71

1/d
=


## Page 72

[No extractable text; scanned page or image]

## Page 73

[No extractable text; scanned page or image]

## Page 74

[No extractable text; scanned page or image]

## Page 75

[No extractable text; scanned page or image]
