# T6_Unsupervised.pdf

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

[No extractable text; scanned page or image]

## Page 7

[No extractable text; scanned page or image]

## Page 8



## Page 9

[No extractable text; scanned page or image]

## Page 10

[No extractable text; scanned page or image]

## Page 11

[No extractable text; scanned page or image]

## Page 12

c

## Page 13



## Page 14

1−=Pr         x=0
                                              0       (         0)




                                                 1−x                                1−x
                               x                                   x
Pr      x        =P              1−                 +P             1−
     (         )        0    0   (          0)               1 1     (          1)

## Page 15

D = x ,x      ,...,x
       1    2       n


i j

## Page 16

[No extractable text; scanned page or image]

## Page 17

ˆ     ˆ
                          f    x    ,θ       Pr   
                            x    k    i    i      (   i)
                              (             )
               ˆ
Pˆr  x ,θ         =
        i   k           c
    (            )
                                           ˆ     ˆ
                            f    x   ,θ         Pr   
                             x     k     j    j      (   j)
                              (               )
                       j=1









                              n
                          1
           ˆ                      ˆ               ˆ
          Pr                    Pr    x ,θ
              (    i)                     i   k
                      =              (             )
                          n  k=1

## Page 18

1                d               1               T
                                     −1                                           −1
ln  f        ,θ        =     ln  C     −      ln(2)−           x   −μ        C      x   −μ
       (   k    i   i)               i                         (   k      i)     i   (  k      i)
     x x
                           2                2               2




                                   Pr           i=1,...,c
                                           i

## Page 19

n                                                         n
                                                                                    −1
                    ˆ                                                        ˆ
    Pr   x ,θ              ln   f   x    ,        =       Pr   x ,θ C              x    −μ      =0    i=1,...,c
            i    k                x(    k    i   i)                  i   k         i  (  k       i)
                           i                            
        (             )                                           (            )
k=1                                                      k=1




                                     Ci



              n

                  Pr   x ,μˆ x
                      (   i   k     )   k
              k=1
  μˆ
    i=         n

                    Pr   x ,μˆ
                        (   i   k     )
            k=1

## Page 20

[No extractable text; scanned page or image]

## Page 21

[No extractable text; scanned page or image]

## Page 22

j = 1                                                                j = 2

                              j = 3                                                                j = 4

From Tommi Jaakkola, MIT AI Lab

## Page 23

j = 5                                                                j = 6

                              j = 7                                                                j = 8

From Tommi Jaakkola, MIT AI Lab

## Page 24

j = 9                                                                j = 10

                              j = 11                                                               j = 12

From Tommi Jaakkola, MIT AI Lab

## Page 25

[No extractable text; scanned page or image]

## Page 26

From Tommi Jaakkola, MIT AI Lab

## Page 27

xk

                                                                                                                  j,



                                                                                                                          Pˆr()
                                                                                                                                  i



                                                       ˆ                        ˆ
                                  1      d      x ,μ          d          x ,μ                    j     i
                                           e(     k      i)         e(     k       j)
ˆ
Pr    x ,μˆ
     (    i     k      i)  = 

                                  0                               otherwise
                               

                         n
                   1                                         n
                                                               i
ˆ                             ˆ
Pr            =             Pr     x ,μˆ               =
         i                      (    i     k      i)
                       
                   n   k=1                                    n

                n
          1
                     ˆ
μˆ   =              Pr     x ,μˆ               x
   i                      (    i     k      i)    k
              
          n    k=1
            i

## Page 28

[No extractable text; scanned page or image]

## Page 29

Initial centroids                                                        j = 1

j = 2                                                                      j = 3

## Page 30

c    n                           b

                          ˆ                  ˆ
J                        Pr     x ,θ              d      x ,μˆ
  Fuzzy                            i     k            e(     j     i)
          =                 (                )
               i=1  k=1





                       n                          b

                                              ˆ
                           Pˆr   x ,θ              x
                                    i     k            k
                              (                )
                     k=1
           μˆ    =
              i          n
                                                    b

                                                ˆ
                             Pˆr   x ,θ
                                       i    k
                                 (                )
                        k=1

## Page 31

μˆ i




                          n                           b

                                                  ˆ
                              Pˆr    x ,θ              x
                                        i     k            k
                                  (                )

                         k=1
μˆ   =  arg max
  i                          n
                                                        b
                  x
                    k

                                                    ˆ
                                 Pˆr   x ,θ
                                           i    k
                           
                                      (                )
                            k=1

## Page 32

[No extractable text; scanned page or image]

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

[No extractable text; scanned page or image]

## Page 40

1

a       =                                d        x ,x
    i                                          (       i          j  )
                            
                N         x
                      l       j       l


                  1

b       =                                   d        x ,x
   i                                              (       i          j  )
                              
               N            x
                     m         j       m


S        =                      b      −a                   max                a ,b
    l                        (      i             i  )                      (      i        i  )
                 
                xil

                                                                                                                                                                    

## Page 41

[No extractable text; scanned page or image]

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

d(x ,x             )d
                                                         i       j             o

do



                                                                 T
              2                                                          −1
          d       (x ,x           )=         x     −x                Σ           x     −x
             M          i       j         (      i          j  )              (     i           j)

## Page 48

[No extractable text; scanned page or image]

## Page 49

D = x ,x              ,...,x
                                        1     2           n


                                                                        D ,D        ,...,D
                                                                           1      2           c




                                                        c
                                                                                 2
                                             J    =                 x−m
                                               e                              i
                                                      
                                                      i=1   xD
                                                                 i

•
      mi                                                                                                                   Di

## Page 50

cn/c!

## Page 51

Je


                                                                     Ji


                   c
                                                                                                               2                                             1

J        =                J                              J        =                    x−m                                              m           =                           x
    e                          i                             i                                            i                                     i
                                                                                                                                                                   
                 i=1                                                    xD                                                                                 n       xD
                                                                                 i                                                                              i            i

## Page 52

2                                      2
                                                                                       

J         =                     x−m                           +       xˆ−m                           =
     j                                              j                                      j
                 

                xD
                          j


                                                                                        2

                                                                                                                                                  2
                                                              xˆ−m                                       n                                                                       n                                    2
                                                                                  j                         j                                                                       j

          =                     x−m                     −                                    +                       xˆ−m                              =J               +                    xˆ−m
                                                    j                                                  n    +1(                           j  )                      j          n    +1                           j
                                                                                                         j                                                                       j

                xD                                              n        +1
                          j                                           j

## Page 53

2
                                     2              n
  n                                                    j
    i


             xˆ−m                                              xˆ−m

n   −1                          i                 n    +1                           j
  i                                                  j

## Page 54

update mi

## Page 55

[No extractable text; scanned page or image]

## Page 56

[No extractable text; scanned page or image]

## Page 57


          min_samp                
min_samp=4


                                

## Page 58


          min_samp                
min_samp=4


                                

## Page 59

[No extractable text; scanned page or image]

## Page 60

[No extractable text; scanned page or image]

## Page 61



## Page 62

[No extractable text; scanned page or image]

## Page 63




                                   =                           = 
= 

## Page 64



−

## Page 65

min_samp

## Page 66

[No extractable text; scanned page or image]

## Page 67

[No extractable text; scanned page or image]

## Page 68



## Page 69

[No extractable text; scanned page or image]

## Page 70

[No extractable text; scanned page or image]

## Page 71

[No extractable text; scanned page or image]

## Page 72

[No extractable text; scanned page or image]

## Page 73

[No extractable text; scanned page or image]

## Page 74

[No extractable text; scanned page or image]
