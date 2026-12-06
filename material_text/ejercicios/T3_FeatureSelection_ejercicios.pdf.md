# T3_FeatureSelection_ejercicios.pdf

## Page 1

Exercises MLEARN


Chapter 3. Feature selection





                                   February 2026

## Page 2

Exercise 1
Let S B and S C be two real symmetric matrices of dimension d×d. The generalised
eigenvectors are defined as S B w j = j S C w j and the eigenvalues can be obtained by
solving the equation:
                           S B − j S C = 0
If S C is positive definite, eigenvectors can be normalized in such a way that w Ti S C w j = ij
and w Ti S B w j = ij   ij , where ij is a Kronecker delta that takes the value 1 only if i = j.
Assume that n (< d) vectors w j are grouped in the columns of W, so that the following
matrices are built: S C = W T S C W and S B = W T S B W .
    1) Prove that S C is the identity matrix (of dimensions n×n) and that S B is a diagonal
       matrix whose elements are n generalized eigenvectors j .
    2) Compute the value of J = S B  S C  .
    3) Assume that matrices S B and S C are computed from the observation vectors x of
         all classes as the interclass and intraclass dispersion matrices respectively. Prove
        that the value of J = S B  S C  is unaltered if the vectors are modified in this way
      y = QDW T x , where Q is a rotation matrix (and hence orthogonal), and D is a
       non-singular diagonal matrix.

Note: Have in mind that W T W = I and that WW T is singular. Use AB = A B .


Exercise 2
                                                                                                d  of a database isUse the transformation  z n = w T ( x n − m ) whereby a vector x n 
converted to a scalar value. Prove that the maximum of
                                           N
                                              z n2                       =n 1
with the unit-norm constraint for w, is obtained when w is the eigenvector associated to
                                    N
                              x n − m )( x n − m )T .the maximum eigenvalue of S =  (
                                          n=1
                                           N
Hint: Define a Lagrangian to maximize     z n2 with the restriction wTw ≤ 1.                      =n 1


Exercise 3
                d 1                                                1  c
                                     m i . ProveLet m i      be a set of c linealy independent column vectors and m =                                                                   c  i =1
that the rank of the scatter matrix of mi vectors:





                                                                      2

## Page 3

 ( m1 − m )T                                                                                    
                   c                                         T                                       ( m 2 − m )T        m i − m )( m i − m ) =  m1 − m m 2 − m   m c − m                 S B =  (
                             i =1                                                                     
                                                                                    T                                                                          (                                  m c − m ) 
is min(d, c-1). To that end, follow these steps:

    1.  Prove that the columns of S B are linear combinations of the c vectors m i − m .
    2.  Prove  that vectors m i − m,  i = 1,..., c  are  linearly dependent. Explain why
       rank ( S B )  min ( d , c − 1) .
    3.  Verify that c − 1 vectors are linearly independent, so that we can conclude
       rank ( S B ) = min ( d , c − 1) .

                                                                    c
Hint: vectors xi are linearly independent if                  i x i = 0 implies =i  0 for all i.                
                                                                                                            i =1

Exercise 4
Let  the  transformation  of  a  vector x  of d components  into  a  scalar  feature:
 z n = w T ( x n − m ) for n = 1,…, N.
    1) Compute the vector w that solves
                       w T S B w
                          max   T         .
                                     w w S C w
    2) Define the matrices SB and SC if we want to maximize the discriminability among
        classes.
Note that this is the problem addressed in the theory lectures for d’ = 1.

Hint: compute the gradient of the quotient with respect to vector w.


Exercise 5
Which  matrix W  of  dimensions  d×d’  (d’<d) maximizes  the power  of  vector
z n = W T ( x n − m ) if we impose that columns of W have to be unit norm?





                                                                      3

## Page 4

Solutions

Exercise 1

This exercise looks harder than it really is.
    1. Assuming that w Ti S C w j = ij and w Ti S B w j = ij   ij , we can stack the vectors w in
      rows to the left and in columns to the right. Same can be done :

         w 1T                                        w 1T 
            T                                           T 
             w 2                                         w 2            S C  w 1 w 2    w 3  = I            S B  w 1 w 2    w 3  =                                                         
            T                                           T 
         w d                                         w d  

      and write the matrix equations: W T S C W = I , W T S B W = .
         If some columns are removed from W, the righthandside of the equations are the
        identity  matrix  of  size  n, and  a  diagonal  matrix  containing  generalized
       eigenvalues, respectively.

2. By using the property AB = A B on the equations derived in the previous section,

                                                                 n
                    i .     it is easy to conclude that  J = S B  S C =
                                                                                                                   i =1
3.  If we transform the vector x into y, the scatter matrices become:

              S C , y = QDW T S C WDQT ,  S B , y = QDW T S B WDQT

   Using again AB = A B , it is straightforward to verify that J is unaltered.

Exercise 2

The problem is as follows:
                                    N
                    max    z n2  subject to w T w = 1                             w 
                                               n =1

This problem is not convex due to the constraint: the circumference is not a convex set.
However, in order to apply convex optimization principles (see chapter 4.2 on SVM), we
can reason in this way: the function to be maximized is


                        N        N
                                                                             T Sw                          z n2 =        T ( x n − m )( x n − m )T w = w        w
                               n =1         n =1

where S is a positive definite matrix and hence w T Sw is a paraboloid of elliptic section that grows
larger with the w. Therefore, the maximum of the problem has to be the same of the maximum of


                                    N
                    max    z n2  subject to w T w  1                             w 
                                               n =1

                                                                      4

## Page 5

which is a convex one. Therefore, let us use the KKT conditions as follows. Let us first
build the Lagrangian and maximize it:


                               N
                               1 − w T w                                   = w T Sw +                                                  1 − w T w             L ( w , ) =                                 z n2 + (                                                          )                                                                          (                                                                                     )        
                                        n =1
           w L ( w , ) = 2Sw − 2w = 0      Sw = w

From this equation, the solution  is an eigenvector of S, and the multiplier  is  its
corresponding eigenvalue. Since S has d eigenvalue/eigenvector pairs, we need to
determine which one is maximizing this expression. By replacing  it back into the
problem:
                                N
                  max    z n2 = max w T Sw = max w T w                          w       w            w
                                          n =1

It is again clear that the maximum is achieved when the norm of w is maximum (that is,
w lies in the circumference of radius 1) and  is also maximum. Therefore, w is the
eigenvector associated to the maximum eigenvalue of S.


Exercise 3

    1.   It is easy to see that the j-th column of SB is a linear combination of the columns
       vectors in  m1 − m m 2 − m   m c − m  where the coefficients of the linear
       combination   are   the   elements   of   the    j-th   column   of   matrix
          m1 − m m 2 − m   m c − m T .
              c                      c                    c      c  c
    2.                       m i = 0 , hence there is a non-null set of    (      m i − m ) =             m i − cm =                    m i −                     i =1                               i =1                             i =1     c  i =1
        coefficients for a zero linear combination. Therefore the number of linearly
       independent vectors is less than c.
    3.  Let us see if there is a non-null set of coefficients i for the linear combination
                                                           c −1
                i ( m i − m ) = 0              
                                                                                               i =1
                                         c
       Let us define A =           i , then          
                                                                i =1
                         c −1                      c −1     A  c           c −1    A     A
                      i −    m i − m c = 0             i m i − Am =              i m i −                        m i =                                          i =1                                    i =1       c   i =1               i =1      c      c
      But since all mi are linearly independent, mc cannot be written as a linear
       combination of mi and hence A = 0 and i = 0.


Exercise 4


    1) We will compute the maximum:

                        w T S B w
                           max   T
                                      w w S C w
                                                                      5

## Page 6

by equating the gradient to zero:
         w (          w T S B w )               w T S C w − w T S B w  w (                           w T S C w )  2S B w w                                                                                     T S C w − 2 w T S B wS C w  w T S B w w   T    =                                     2             =                           2        = 0
  w S C w                                     (                 w T S C w )                                    (                                       w T S C w )

The denominator is never null if SC is full rank, so we can safely zero the nominator to
obtain:

                      S B w w T S C w = w T S B wS C w
                     w T S B w                      S B w =   T    S C w
                     w S C w

             w T S B wwhere we can call =   T         . Now, we know from Exercise 1 that this quotient is the
             w S C w
function J in exercise 1, so the maximum  is obtained when w  is the generalized
eigenvector associated to the maximum generalized eigenvalue.

    2) According to what has been explained in class, this quotient is the discriminability
      between classes in the 1D space where the vector x is projected. Therefore,
       matrices SC and SB are the total scatter matrix and the inter-class scatter matrix
        respectively.


Exercise 5

Following the proof in the slides of this chapter, the matrix W contains in its columns the
d’ eigenvectors of

                                     N
                      S =     ( x n − m )( x n − m )T          
                                            n=1

associated to the d’ largest eigenvalues.





                                                                      6
