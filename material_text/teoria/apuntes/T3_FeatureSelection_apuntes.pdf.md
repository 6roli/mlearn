# T3_FeatureSelection_apuntes.pdf

## Page 1

[No extractable text; scanned page or image]

## Page 2

[No extractable text; scanned page or image]

## Page 3

[No extractable text; scanned page or image]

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

[No extractable text; scanned page or image]

## Page 10

  

## Page 11

[No extractable text; scanned page or image]

## Page 12

z2


                                         Decision
                                         boundary

## Page 13

[No extractable text; scanned page or image]

## Page 14

[No extractable text; scanned page or image]

## Page 15

T                                  d           d'      T        d'd
z   =  W       x    −α               x         ,z          ,W                        d  '   d
  k           (   k      )


          

          

## Page 16

d
                                                                     x













                  N
                                                                                 2
J=                                               +α−x
                                           k                              k
                                                                                 2
              Wz
                k=1

## Page 17

T
z       =W                  x       −m
   k                     (      k              )

## Page 18

[No extractable text; scanned page or image]

## Page 19

x2                                                                                                    x2

                                                                                                                                w1

                                                                                   w2

                           x1                                                                                                   x1



                                                                                              z2

                                                                                                                                       z1

## Page 20

T
                                       
W=U V

                                   
                                     =   

                                         0
                                         

## Page 21






                      N
                                       T
                                                 T
W=argmax                 (x    −m)       WW        (x    −m)
                             k                         k
               W    
                     k =1

## Page 22

d                              d

                                                                                                                
                                                T                                                   T

W      =    arg max                         w Sw               +                    E     −   w w
                                                i         i                   i   (                i       i)
                         W                                        

                                    i=1                             i=1                                         

## Page 23

Sw          =w
                                 i          i       i




  d                              d                                     d
            T                                     T
        w Sw               =            w w                 =E               
             i         i                   i      i      i                        i
                                                                    
i=1                              i=1                                    i=1

## Page 24

[No extractable text; scanned page or image]

## Page 25

×          ×                  ×

                  x = Wz+m

## Page 26

T   −1
                           (x−m)       S    (x−m)=K
                           T
                                   −1     T
                 (x−m)       W       W     (x−m)=K

                                              z
                                              T   −1
                                             z      z=K
                          2         2              2
                         z        z              z
                          1         2              d
                              +         +...+          =1                                                    K
                                                                                                                  i
                        K       K             K
                            1        2              d





  z2

  2
                                      x=Wz+m
                           z1
                                                                     m


                                                                                                       x1

## Page 27

[No extractable text; scanned page or image]

## Page 28

10                                                                                          10
                                  8                                                                                            8
                                  6                                                                                            6
                                  4                                                                                            4
                                  2                                                                                            2

                                  0                                                                                            0
                                  -2                                                                                          -2
                                  -4                                                                                          -4
            T   −1
                                  -6                                                                                          -6
(x−m)         S     (x−m)=K
                                  -8                                                                                          -8
                                 -10                                                                                         -10
                                                 -5             0              5             10            15                                -5             0              5             10            15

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
                                                                                            -5             0              5             10            15

## Page 29

[No extractable text; scanned page or image]

## Page 30

[No extractable text; scanned page or image]

## Page 31

[No extractable text; scanned page or image]

## Page 32

[No extractable text; scanned page or image]

## Page 33

10                                                                                                   10

8                                                                                                     8
                                               w                                                                                         w
6                                                                                                     6

4                                                                                                     4

2                                                                                                     2

0                                                                                                     0
-2                                                                                                    -2

-4                                                                                                    -4

-6                                                                                                    -6

-8                                                                                                    -8

-10                                                                                                 -10
                -5             0             5             10             15                                        -5              0             5             10             15

## Page 34

[No extractable text; scanned page or image]

## Page 35

[No extractable text; scanned page or image]

## Page 36

m1

m

m2

## Page 37

[No extractable text; scanned page or image]

## Page 38

T                      d            d'      T        d'd
z   =  W x                x         ,z          ,W                         d  '   d
  k             k











                                                          1/2
                                                                 d/2
                                             V=V        S     K
                                                     d

           T
               −1
                                                            1        d/2
  x−m        S      x−m       =K
(         )       (         )
                                                                              d even
                                                         (d  / 2)!
                                                    
                                             V
                                               d= 
                                                        d   d−1
                                                      2          !
                                                         (  2  )    (d−1)/2
                                                                               d odd
                                                        d!

## Page 39

1/ 2
                                           T
                                       W S W
                                                B


                                                          T
                                                     W S W
                                                               B
                             W    =   arg max
                                                          T
                                               W
                                                     W S W
                                                              C






                                                                   −1
           S W=S W                                            S S W=W
              B              C                                     C     B



## Page 40

T
                                                                               d  '
                                        W S W
                                                   B
                                                              =                    
                                                                                        i
                                              T
                                                                         =
                                        W S W                                  i=1
                                                   C


                                                                                  ≤







rank        S          min        d ,c−1             and  rank             S        =   d           min        d ,c −1
          (    B)                (               )                        (    C)                            (               )

## Page 41

[No extractable text; scanned page or image]

## Page 42

−

## Page 43

fx(x |1)

                 fx(x |2)

                                    fx(x |3)

## Page 44

[No extractable text; scanned page or image]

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
