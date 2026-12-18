# T3_FeatureSelection_ejercicios.pdf

## Page 1

Exercises MLEARN


Chapter 3. Feature selection













                                                                                                   February 2026

## Page 2

Exercise 1
Let
eigenvectors are defined as
solving the equation:



If
and                              , where
Assume that n (< d) vectors
                                           T                              T
matrices are built: SC             =  W S CW and SB                =  W S BW .
     1)    Prove that SC is the identity matrix (of dimensions n×n) and that SB is a diagonal
           matrix whose elements are n generalized eigenvectors                                         .

     2)    Compute the value of                                     .
     3)    Assume that matrices
           all classes as the interclass and intraclass dispersion matrices respectively. Prove
           that the value of                                 is unaltered if the vectors are modified in this way

           non-singular diagonal matrix.

Note: Have in mind that


Exercise 2
Use the transformation                                                                                            of a database is
converted to a scalar value. Prove that the maximum of


with the unit-norm constraint for w, is obtained when w is the eigenvector associated to
                                                      N
                                                                                     T
the maximum eigenvalue of S=                             (xn   −m)(xn        −m)       .
                                                    
                                                     n=1

Hint: Define a Lagrangian to maximize                                      with the restriction wTw ≤ 1.



Exercise 3
                                                                                                                          c
                                                                                                                     1
Let                    be a set of c linealy independent column vectors and m                                                m i  . Prove
                                                                                                                  = 
                                                                                                                     c   i=1
that the rank of the scatter matrix of mi vectors:



                                                                                                                                           2

## Page 3

is min(d, c-1). To that end, follow these steps:

       1.     Prove that the columns of S                               are linear combinations of the c vectors m                                             m .
                                                                    B                                                                                     i −
       2.     Prove         that      vectors                                                 are      linearly         dependent.              Explain           why
                                                               .
       3.     Verify that c − 1 vectors are linearly independent, so that we can conclude
                                                               .
Hint: vectors xi are linearly independent if                                                                             i    =   0 for all i.

Exercise 4
Let      the       transformation                 of      a    vector          x    of      d     components                into       a     scalar        feature:

       1)     Compute the vector w that solves

       2)     Define the matrices SB and SC if we want to maximize the discriminability among
              classes.
Note that this is the problem addressed in the theory lectures for d’ = 1.

Hint: compute the gradient of the quotient with respect to vector w.


Exercise 5
Which           matrix          W       of      dimensions               d×d’         (d’<d)         maximizes                the      power          of      vector









                                                                                                                                                                        3

## Page 4

Solutions

Exercise 1

This exercise looks harder than it really is.
      1.     Assuming that                                       and                                , we can stack the vectors w in
             rows to the left and in columns to the right. Same can be done :






             and write the matrix equations:
             If some columns are removed from W, the righthandside of the equations are the
             identity        matrix        of     size      n,    and      a    diagonal          matrix        containing            generalized
             eigenvalues, respectively.

2.    By using the property

      it is easy to conclude that                                                        .

3.    If we transform the vector x into y, the scatter matrices become:



      Using again

Exercise 2

The problem is as follows:




This problem is not convex due to the constraint: the circumference is not a convex set.
However, in order to apply convex optimization principles (see chapter 4.2 on SVM), we
can reason in this way: the function to be maximized is

                                       N              N
                                              2               T                                T            T
                                            zn   =               (xn   −m)(xn          −m)       w   =w Sw
                                                   w
                                       n=1           n=1

where S is a positive definite matrix and hence
larger with the w. Therefore, the maximum of the problem has to be the same of the maximum of

                                                            N
                                                                   2                         T
                                                  max            zn  subject to  w w1
                                                    w     
                                                           n=1

                                                                                                                                                       4

## Page 5

which is a convex one. Therefore, let us use the KKT conditions as follows. Let us first
build the Lagrangian and maximize it:

                                               N
                                                     2                T             T                     T
                            L(w,)=                zn  +1−w w                =w Sw+1−w w
                                                             (             )                     (             )
                                             
                                              n=1

                            wL(w,)=2Sw−2w                         =0               Sw       =w

From      this    equation,        the    solution       is   an    eigenvector          of   S,    and     the    multiplier        is its
corresponding           eigenvalue.          Since      S   has     d   eigenvalue/eigenvector                 pairs,     we    need      to
determine which one is maximizing                              this    expression. By replacing                   it   back into the
problem:



It is again clear that the maximum is achieved when the norm of w is maximum (that is,
w lies in the circumference of radius 1) and is also maximum. Therefore, w is the
eigenvector associated to the maximum eigenvalue of S.


Exercise 3

     1.    It is easy to see that the j-th column of SB is a linear combination of the columns
           vectors in 
           combination               are       the       elements           of      the        j-th      column           of       matrix
                                                                   .
              c                      c                     c               c
                                                                       c
     2.          (mi    −  m)   =       mi    −  cm    =      mi    −         mi    =  0 , hence there is a non-null set of
                                                                       
             i=1                    i=1                   i=1          c  i=1
           coefficients for a zero linear combination. Therefore the number of linearly
           independent vectors is less than c.
      3.    Let us see if there is a non-null set of coefficients i for the linear combination



           Let us define                          , then



           But     since     all   mi    are    linearly      independent,           mc    cannot       be    written      as   a   linear
           combination of mi and hence A = 0 and i = 0.


Exercise 4


     1)    We will compute the maximum:

                                                                       T
                                                                    w S Bw
                                                            max
                                                                       T
                                                               w
                                                                    w S Cw

                                                                                                                                           5

## Page 6

by equating the gradient to zero:



The denominator is never null if SC is full rank, so we can safely zero the nominator to
obtain:
                                              T            T
                                      S Bw w S Cw     =w S BwS Cw
                                                 T
                                               w S w
                                                    B
                                      S Bw=              S Cw
                                                 T
                                               w S Cw

where we can call
function   J in   exercise    1, so    the maximum        is obtained     when     w is   the   generalized
eigenvector associated to the maximum generalized eigenvalue.
    2)   According to what has been explained in class, this quotient is the discriminability
         between classes in the 1D space where the vector x is projected. Therefore,
         matrices SC and SB are the total scatter matrix and the inter-class scatter matrix
         respectively.

Exercise 5

Following the proof in the slides of this chapter, the matrix W contains in its columns the
d’ eigenvectors of



associated to the d’ largest eigenvalues.








                                                                                                            6
