# T5_ClassifierCombination_apuntes.pdf

## Page 1

[No extractable text; scanned page or image]

## Page 2

[No extractable text; scanned page or image]

## Page 3

[No extractable text; scanned page or image]

## Page 4

In general:                                  regression

              prediction      > classification

 AI                generation (ofcontents) → generative AI
 (UL)
           activy → agents, 22M, ERM, R"...

## Page 5

feature vectors
  y = FCI)
                                Very  empirical we have to try a lot of.

                                 * F modas
 class
  predictive               * and also a  lot  o f  different features.
(  variables)

## Page 6

F
F





      ‒

## Page 7

We  want  to  decirle  if  it is

                         situation ①  or 2 ⇒ This implies

                 we need  different models

 ①


                   1? → F1





②


                   2? → F2

## Page 8

Complexity

 ◦  Complex  models → overfitting

 ◦  Simple  models → underfitting


                                                      depending on the model. _.For the example of the BOX-Tree:


 ±  pictures    {w., was

       To   Íixes
                  ◦ venenos decidir  que modelo es  mejorConsidering we have  two models:

F1: simple
 Fa:  complex        likelihood
                                      Prior.           BAYES                                            indicaría que  Fe
 Pr/Fi/D)  ¥  fCDIF,)-Pr (Fi)             f- (DIF)   > 1       )
                                                                 es mejor
  Pr (FID)    FCD/E) Pr (E)       f (DIF)


        database

## Page 9

Pr                        F                      D                                                                              f                               D F                                                     1                                            (                                                                    (                                                                                    1 )                                                   )   Pr ( F1 )                                =
                              Pr                        F                      D                               D F                                                     2                                            (                                                   )                                         Pr ( F2 )  f (                                                                                    2 )





                                                Simple model
                               ↓                 F2
                                                           f ( D F1 )
                                           D
                                  f ( D F2 )µ Lo entiendo
                                                                    C1
                                                                    F1 ↓

      f (DIF) > 1
        FCD/F)


                 Simple roll will not be able
                   to classify inges  like this ⇒

## Page 10

F(x)


c = 2
                      F1: simple model                             F2: complex modeld = 2
                  10                                                                             10

                   8                                                                            8

                   6                                                                            6

                   4                                                                            4

                   2                                                                            2

 h(x) = 0     0                                                                            0
                       -2                                                                                                  -2

                       -4                                                                                                  -4

                       -6                                                                                                  -6

                       -8                                                                                                  -8

                     -10                                                                                         -10
                         -6        -4        -2      0       2      4      6      8      10                    -6        -4        -2      0       2      4      6      8      10

           NN with a few neurons             NN with many neurons

## Page 11

K ( h, D ) = K ( h ) + K ( D using h )





•  h
                                            K(h) = ·h
•          D       h
                                                                                                                               i ( N )                                  K(D using h) = 
                                                                                                                                                        leaf nodes
•                                                            K(h, D)

## Page 12

»
                   train

                      test



                                                 sinkhole                                   Complex model
Row: spit of the DB           →   QDA       QDA      ↓ LA

## Page 13

Trade OFF   Between BIAS-VARIANCE
                    ⇒ WE WANT LOW VARIANCE!                               to  depend on the data split
we don't want the model

## Page 14

TRADE OFF-GRÁFICA





                                                               test en"

                                                         variar"


                                    BIAS

## Page 15

[No extractable text; scanned page or image]

## Page 16

[No extractable text; scanned page or image]

## Page 17

1nFnemnee

 tus
  high variant

## Page 18

•

•

•

## Page 19

[No extractable text; scanned page or image]

## Page 20

CAPTURE DIVERSITY  in OUR DAYA → Reduces variance


                                      splitting DB  in the overlapping subsets    → generate diversity by
in BAGGING

                                                            on data  (bagging) &  on fecitres.
                  generate diversity  by  randomizing In RF

## Page 21

Training on  = x1 , y1 , x 2 , y 2 ,    , x N , y N 
 1 initialize K , m
 2 for k = 1: K
 3    Draw a bootstrap sample    k by randomly sampling n vectors with replacement from
 4    Grow a decision tree Tk on    k
 5                i. At each node
 6          − Randomly select m features from the total d features
 7          − Find the best feature and threshold among these m to split the node
 8                ii. Recursively split the nodes until a stopping criterion is met
 9     Sto re the trained tree Tk
10 end


Prediction on a new vector
    Classification: return majority voting among T1 ( x ), T2 ( x ),..., TK ( x )

                                                 K
   Regression: return average prediction                                                          1     Tk ( x )                                            K               k =1

## Page 22

[No extractable text; scanned page or image]

## Page 23

[No extractable text; scanned page or image]

## Page 24

la is trying  to capture shortcomings
                                               Boosting         testBagging                                                                           of  C1, C2, (3..-CK-1                                                    ✗

           "↳
                           C
                                     soft                  k
                               ①                                             or     j                                                     n
                     l                                      →                    soft or     y          TRAINS           Z          hard                                               :                           ② ante                               ③ 48a             where C,                      hard                                        Comb.            les                                                                                                                   .. not doing                 is not doing                          C4                                                                                                                        Combining                                                                          good             good
                                                                            test
                                         ↳





                                                                               Cn


Aduboost

                     DB  to be taken
Wie (i): probab  of ±:  in
           for training in  CK
                     N
       Σ, Wn (i) =L  7h
                         ¿=.

         M: #of  component  classifiers

## Page 25

•           D1      n1        D
•               C1
•           D2      n2
               C1:                                      C1
                            n   n1
•               C2
•          D3
    n  n1  n2        C1    C2

•


                              n2

                      n1

## Page 26

xi

                               xi





                                          M


we use the ever to
adapt  the probability



 The most difficult

 simples ⇒ ↑ W
                       M
                                 M

## Page 27

m: hypermntar  if we take
 a  los we comightaterfit.

## Page 28

[No extractable text; scanned page or image]

## Page 29

Probabilities are increased                                                              Now we see they are corretly
                                                                                    (will be taken          Classified in C2
                                                            as samples
                                                                      for Cz and
                                                                           some  other)
           O





 C1
(Stump)

## Page 30

M
               g                          h                                           ( x )    i = 1,..., c                                                  i (                  x ) = k                                                    k , i         k                                      k =1

                 h                     x )    i = 1,..., c                   M , i (





                 h                     x )    i = 1,..., c                                         3, i (


                 h                     x )    i = 1,..., c                                        2, i (



                 h                     x )    i = 1,..., c                                            1, i (

## Page 31

[No extractable text; scanned page or image]

## Page 32

M


                              Ck

      E = 1/ 2 − G   for some G  0                k                k                      k


    M               M                     M                                                                             2E =   2 E            1 − E                =    1 − 4G                                                 2  exp                                −2  G                    k (                              k )                                                       k                                                                                 k                                                                                                                          k =1                           k =1                      k =1    

## Page 33

F(x)

## Page 34

F(x)

## Page 35

We  can see Junt  the classifiers we  have seem have  all different Nate:

 some are more  "circled"other  more "Step-sized"

Proposal:  why don't we combine  the  different  natured classifiers.

                                                            combination of discrimmnts: sin dar más importancia a  ninguno en concreto

                                                 > creo que quería decir
Method:  stacking    Vector of                                     size C
                   different classifiers               Es %.:(11=1

                                           1) CI)
                                      (I    get)   soft or                                        hard                          Caz
                                              combining
   train                 :                                                        Discriminants muy be weighted
                                   Jules

                           n       test                   c

                                . & wagaia.rs


                             for discriminant  .. Another classifier


     9. cel           Blending

                           classifier

          9,'"

                    Inc:\

## Page 36

c
   g  = 1         kj
  j =1

## Page 37

[No extractable text; scanned page or image]

## Page 38

[No extractable text; scanned page or image]

## Page 39

Each one of

## Page 40

[No extractable text; scanned page or image]

## Page 41

Each one of the neurons

is a classifier now

## Page 42

[No extractable text; scanned page or image]

## Page 43

[No extractable text; scanned page or image]

## Page 44

p
k    N

                N    k        N − k                                   pˆ  = k / N                                             ML      Pr( k ) =                  1 − p )                   p  (
                k 

    N                     pˆ ML
        

                p                  pˆ                                              ML
     p − l , p + u                         

                                                        N ( p −l ) 
                                                l                   N   k       N − k       Pr k / N  p −  =          p (1 − p )                                   2                                        k = 0    k 
                                                              N ( p +u ) 
                            u                         N   k       N − k       Pr k / N  p +   = 1 −          p (1 − p )                                     2                                             k = 0    k 

## Page 45



## Page 46

≤ p-y')   Pe    Acaray    ½ ≥ Pr (En
          Precision
                                    + 81')         Recall   ⅔ ≥ Preto ≥P



↑- confidence interval



                                                        A
      with 95%                        A         ü                                1
                                                                 Pa   ↑

## Page 47

Another way OF COMPARING
                                           TWO  CLASSIFIERS





               Left problem                                              Right problem





https://en.wikipedia.org/wiki/McNemar%27s_test

## Page 48

Right  problem   Left  problem

                               why  Lo coses                                                                                      - MI  ◦ Model 1  wrong  40 cases
                              42       "    30 Cases                        30 Cases   ◦ 12           "


                                                     Aquí en   cambio   Corrige 15observando  que   tipo de eaves  hue  mil Mz          →                                     ver  donde 42 se equivocaba
veros que solo 1 91    lo corrige
                                                         no podemos  decir  que  es eveles
 → M1  is "almost   useless"
                                                    por  U2 Sigue surdo  dejar

## Page 49

[No extractable text; scanned page or image]

## Page 50

     1         for n  d + 1
                df ( n, d ) =         1      n − 1                             for n  d + 1                                  n −1          2         i = 0    i          





    
    ≈

## Page 51

detecta  el  3.8% de piezasEl modelo no
                                  luce entrenado
 defectuosas. → el moro _
           muchas más samples de "no defective"           con
                         IMBALANCED

## Page 52

AMBIGUITY MATRIX  DEL  Ejemplo  Anterior:
                                                           C classes:

                                                       C1    C2
                                       Ni» Nj    for some    i, j  E 21,....ch

                                                                              1
                                                                  380
                                                          9620
                                                                                   samples
                                                                             samples
                                                                                Prewo) -9612%  3,8%# (Wi)




                                     −


                                                    
                                                 specificity   Recall

## Page 53




f(x|0)
f(x|1)
f(x|0)Pr(0)
f(x|1)Pr(1)
Samples from 0
Samples from 1

## Page 54

We  cannot  compute  MAP  in this case  because:


   Pr (wilt) ½  Pr (walk)
           WZ



   f (☒ 1W,) Prewil ≥ fcxiwal.fr Cwa)



                  Muy diferentes →  Implicaciones?
                en Imbalanced
                     clases


 ALTERNATIVAS A MAP:
② Bayesian Risk  cost function  gice) =-¿(11W)


③ NEYMAN-PEARSON:

## Page 55

para 2=2  Solo
                                                                                 necesitamos
                                                     c                                                    1 µ.
                  minimize   t log z ( x )                                                          k k        k              −                        w
                                                   k =1



               
                                                   

## Page 56

x’

Se CREAN:
                                                is a random value in (0,1)                                                                            x’= xi + (1-)xj Synthetic samples                                                             xi

                                                                            xjAverage samples)





                    Imbalanced Classification | Handling Imbalanced Data using Python
                       (analyticsvidhya.com)

## Page 57

[No extractable text; scanned page or image]

## Page 58

[No extractable text; scanned page or image]

## Page 59

https://www.youtube.com/watch?v=eRUEVYndh9c
https://www.ajl.org/

## Page 60

[No extractable text; scanned page or image]

## Page 61

Why this decision?
                   Why not something else?
                   When do you succeed?
                   When do you fail?
                   When can I trust you?
                   How do I correct an error?



                                                                          •  Saliency Maps
 Output                                                                •  Integrated Gradients
prediction                                                              •  Activation Maximization
                                                                          •  Occlusion Sensitivity
     yi                                                                •  Class Activation Mapping
                                                                          • LIME

## Page 62

[No extractable text; scanned page or image]

## Page 63

[No extractable text; scanned page or image]

## Page 64

[No extractable text; scanned page or image]

## Page 65

[No extractable text; scanned page or image]

## Page 66

[No extractable text; scanned page or image]

## Page 67

[No extractable text; scanned page or image]

## Page 68

[No extractable text; scanned page or image]

## Page 69

[No extractable text; scanned page or image]
