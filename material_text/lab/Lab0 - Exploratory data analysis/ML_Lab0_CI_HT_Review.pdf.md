# ML_Lab0_CI_HT_Review.pdf

## Page 1

Statistics Review
Confidence Intervals & Hypothesis Testing
              Self-study


                                                   1

## Page 2

Confidence interval for the mean

•   Suppose a sample has been randomly selected from a normal random process with unknown parameters

                                                                                                                                !
•   We want to estimate the actual population mean μ but we can only get the sample mean    .
                     !
    We can use      to find a range of values    lower_value                  < μ < upper-value
    that we can be confident contains the population mean

•   A confidence interval gives a range estimate of values:
     –   Takes into consideration variation in sample statistics from sample to sample
     –   Based on all the observations from one sample
     –   Gives information about closeness to unknown population parameters
     –   Stated in terms of level of confidence

•   Confidence Level  confidence or probability that the interval will contain
the unknown parameter (μo). It is a percentage ( less than 100% ).
                                                                                                                         The colored lines are 50%
                                                                                                                      confidence intervals for the mean
•   The level of significance (α) is the chance that the true population parameter is
not contained in the confidence interval. Therefore, a 95% confidence interval has α = 5%

                                                                                                                                                   2

## Page 3

Confidence interval for the mean

Let us assume the samples have been randomly selected from a normal random process with unknown
parameters (mean and variance).

If the population standard deviation σ is unknown, we can substitute σ by the sample standard deviation (s).
This introduces extra uncertainty, since ‘s’ is variable from sample to sample.

Given a sample, we compute the statistic t , which follows a t-student distribution with n-1 degrees of freedom…

                                                                    !                                !
                                     #−µ                       #                             #                       !
                                              "                                     !
                               $=                $%%%%%#   =            #$%%%%%%       =                  #   −#
                                                                          "                             (   "       )
                                                                  ∑                                ∑
                                      %&     !                 !   "=#                     !  −#    "=#


                                                                   n=2
                                                                   n=3
                                                                   n=6
                                                                   n=+inf
                                                                                                                   n=2
                                                                                                                   n=3
                                                                                                                   n=6
                                                                                                                   n=+inf

                                                        t                                                                                               3
                                       Standard normal, infinite degrees of freedom
f(t)
Pr(t≤T)

## Page 4

−µ
                                                                                                                   !
t follows a t-student distribution with n-1 degrees of freedom                                       "= !
                                                                                                           #"     $

                                                 α=!"!#
For a level of significance


      t∗
Let       be the value such that

                                                                                                                                                   𝛼   = 0.05
             α

                        {           } = Pr {+t∗      ≤  t}
              2 = Pr t ≤−t∗


                                                                                                                                                      !"!#$
             P −t∗      ≤  t ≤  t∗                                                            !"!#$
Then,
                (                  ) = 1−α

                                                                                                                                                                      t
                ⎛                            ⎞
                                                                                                    -t*= -1.96                                  t*= 1.96
             P −t∗      ≤   x −µ0      ≤t∗
                ⎝⎜          s /    n         ⎠⎟= 1−α

                ⎛                                            ⎞
             P x −t∗          s
                                  ≤  µ0 ≤     x + t∗     s
                ⎝⎜             n                          n  ⎠⎟= 1−α



                                                                                                                               ⎛                                  ⎞
                                                                                                                                  x −   t∗   s   ,x + t∗      s
Then we can state that the true mean value µ0 is within this interval
                                                                                                                               ⎝⎜             n                n⎠⎟

with (1-α)% = 95% confidence.

                                                                                                                                                                         4

## Page 5

How do we compute it in practice?

For a confidence level                  !"" ×#!−α$

1. Define the level of significance                   α

2. Compute
                                                                                                                                                     !"!#$
                                                                                                !"!#$
                          !                             !
                      "                          "                     !
                                         !                                                                                                                          t
              ##  =           #$#####$     =                 #  −#
                               "                           (   "      )                              -t*= -1.96                                t*= 1.96
                         ∑                            ∑
                      !  "="                   !−"     "="


3. Find   t *    such that   P  t ≤ − t *               for a t-student distribution with n-1 dof
                                       (           ) = α / 2


                                                    ⎛                                ⎞
                                                      x −   t* s     ,x + t* s
4. The confidence interval is
                                                    ⎝⎜            n                n⎠⎟


                                                                                                                                                                       5

## Page 6

Hypothesis testing

•   In some situations instead of evaluating the value of an unknown population parameter we would like to
    assert if this parameter takes a supposed value or if it is different for two populations
      – Ex: if population mean is smaller than a given value, of two population means differ, etc

•   A statistical hypothesis is an assertion concerning one or more populations. Hypothesis testing
    concerns on how to use a random sample to judge if there is evidence that supports or not the
    hypothesis.

•   The general idea involves
      –  Making an initial assumption
      –  Collecting evidence (data)
      –  Based on available evidence, deciding whether to reject or not reject the assumption

•   It is either likely or unlikely that we would collect the evidence we collected, giving the initial assumption. If
    it is likely, then we do not reject the initial assumption. If it is unlikely, we reject the initial assumption

                                                                                                                                                 6

## Page 7

Hypothesis testing

•  Hypothesis testing is formulated in terms of two competing hypotheses:
       H0: the null hypothesis (initial assumption)
       H1: the alternative hypothesis

•  So, there are two possible outcomes:
       - Reject H0 (and accept H1) because of insufficient evidence in favour of H0
       - Do not reject H0 because of insufficient evidence to support H1


                                                                                                 7

## Page 8

Criminal trial analogy:

•   In a jury trial the hypotheses are:
      – H0 the defendant is not guilty (innocent);
      – H1 the defendant is guilty

Justice assumes: “the defendant is innocent until proven guilty”
In statistics we always assume that the null hypothesis is true

The prosecution team collects evidence
In statistics we collect data

The jury makes a decision based on the available evidence:
•   H0   (innocent) is rejected if H1 (guilty) is supported by evidence beyond "reasonable doubt".
•   If there is insufficient evidence, H0 is not rejected, and assume defendant is not guilty. Failure to
    prove H1     (guilt) does not imply innocence, only that the evidence is insufficient to reject H0.
In statistics, we either reject the null hypothesis or we fail to reject it: define a test statistics, determine
the correct distribution (assuming H0), perform computations and make a decision

                                                                                                                                            8

## Page 9

Hypothesis testing

•     Examples:
        – You have a coin and you would like to check whether it is fair or not. Let p be the probability of heads-
             The two hypothesis are
                • H0: the coin is fair, i.e., p=0.5
                • H1: the coin is not fair, i.e., p≠0.5

        – Let μ be the average grade point average of all American students who major in mathematics. We
             would like to test if the average grade point average of the group is more than 3 (right tailed test)
                • H0:      μ =3
                • H1:  μ >3

                we could also consider other types of tests:
                • H0: μ =3
                • H1:  μ <3 average less than 3, left tailed test

                • H0: μ =3
                • H1:  μ ≠3 average different from 3, two tailed test
                                                                                                                                                                                                    9

## Page 10

Errors in hypothesis testing:
•    Because we are making a decision based on a finite sample, there is a possibility that we will
     make mistakes. The possible outcomes are:

                                                              H0 is true                       H1 is true
                                 Do not reject H0             Correct decision                 Type II error  (β)
                                                                                               (minor mistake)
                                 Reject H0                    Type I error  (α)                Correct decision
                                                              (big mistake)

•    The acceptance of H1                when H0        is true is called a Type I error. Failure to reject H0                          when H1        is
     true is called a Type II error.

                                         α = Pr {Decide H1 H0}                                {                       }
                                         !####"####$       β = Pr Decide H0 H1
                                                   Significance level

              Example: Type I error - convicting the defendant when he is innocent!

•    The lower the significance level is α , the less likely we are to commit a type I error. Generally,
     we would like small values of α , typically 0.05 or less.

                                                                                                                                                                      10

## Page 11

Making the decision:
It is either likely or unlikely that we would observe the evidence we did given our initial assumption
-    If it is likely, we do not reject the null hypothesis
-    If it is unlikely, we reject the null hypothesis in favour of the alternative hypothesis.
In statistics there are two ways to determine whether evidence is likely or unlikely given the initial
assumption:
             - the p-value approach
             - the critical value approach



                                                                                                                                                           11

## Page 12

Making the decision: the p-value approach

p-value:
we determine the probability, assuming that H0 is true, of observing a more extreme test statistic in the
direction of the alternative hypothesis that the one observed.

If the p-value is small ( p-value ≤ α), then it is unlikely: we reject H0
If the p-value is large ( p-value > α), then it is likely: we do not reject H0

Steps.
1.  Specify the null and alternative hypotheses.
2.  Using the sample data and assuming the null hypothesis is true, calculate the value of the test statistic.
3.  Using the known distribution of the test statistic, calculate the p-value: "If the null hypothesis is true, what is
    the probability that we'd observe a more extreme test statistic in the direction of the alternative hypothesis
    than we did?" (Note how this question is equivalent to the question answered in criminal trials: "If the
    defendant is innocent, what is the chance that we'd observe such extreme criminal evidence?")
4.  Set the significance level, α, the probability of making a Type I error to be small — 0.01, 0.05, or 0.10.
    Compare the p-value to α. If the p-value is less than (or equal to) α, reject the null hypothesis in favor of
    the alternative hypothesis. If the p-value is greater than α, do not reject the null hypothesis.

                                                                                                                                              12

## Page 13

Example: H-test using p-values

μ is the average point grade of USA math students

Three possible hypothesis tests (depending on the conclusion we are interested in):

Type                    Null        Alternative
Right-tailed            H0: μ=3 H1: μ>3
Left-tailed             H0: μ=3 H1: μ<3
Two-tailed              H0: μ=3 H1: μ≠3

We have a random sample of n=15 students.
                                                                                                   t = x −µ0;
For hypothesis tests for the population mean we use the t-statistic                                                   which follows a
                                                                                                       s /   n
t-distribution with n-1=14 df

Procedure:
-   Calculate the value of the test statistic on the sample data
-   Calculate the p-value
-   Set the significance level α (e.g. 0.05), and compare the p-value with α

                                                                                                                                         13

## Page 14

Right tailed:     H0: μ=3 H1: μ>3
Suppose the value of the statistic is t=2.5,
α =0.05
p-value = P(t > 2.5 | H0) = 0.0127.
Since 0.0127 < 0.05   we conclude it is unlikely that we would observe such extreme value if H0
were true. We reject the null hypothesis in favour of H1: μ>3
(obs: if α =0.01 we would not reject H0)



                                                                                                                                   14

## Page 15

Left tailed:     H0: μ=3              H1: μ<3
Suppose the value of the statistic is t= -2.5, α =0.05
p-value = P(t  < -2.5 | H0) = 0.0127.
Since 0.0127 < 0.05 , we conclude it is unlikely that we would observe such extreme value if H0
were true. We reject the null hypothesis in favour of H1: μ<3
(obs: if α =0.01 we would not reject H0)



                                                                                                                                                     15

## Page 16

Two tailed:     H0: μ=3             H1: μ ≠ 3
Suppose the value of the statistic is t= - 2.5, α =0.05
P-value = P(t < -2.5 or t > 2.5 | H0) = 0.0254
Since 0.0254 < 0.05, we conclude it is unlikely that we would observe such extreme value if H0
were true. We reject the null hypothesis in favour of H1: μ ≠                  3
(obs: if α =0.01 we would not reject H0)



                                                                                                                                       16

## Page 17

Making the decision: critical-value

critical-value
a critical value is a point on the distribution of the test statistic under the null hypothesis that defines the acceptance/rejection
region of the test. It is compared to the test statistic to determine whether to reject the null hypothesis. The critical value is the
value of the distribution such that α is small (typically 0.01, 0.05, 0.1)

If the the test statistic is more extreme than the critical value: we reject H0
If the the test statistic is less extreme than the critical value: we do not reject H0

Steps:
1.   Specify the null and alternative hypotheses.
2.   Using the sample data and assuming the null hypothesis is true, calculate the value of the test statistic

1.   Determine the critical value by finding the value of the known distribution of the test statistic such that the probability of
     making a Type I error α         ("significance level of the test”) is small (typically 0.01, 0.05, or 0.10)

2.   Compare the test statistic to the critical value. If the test statistic is more extreme in the direction of the alternative than
     the critical value, reject the null hypothesis in favor of the alternative hypothesis. If the test statistic is less extreme than the
     critical value, do not reject the null hypothesis.

                                                                                                                                                                 17

## Page 18

Making the decision: critical-value
The critical value divides the area under the probability distribution curve in rejection region(s) and in non-rejection region.
             - If the test statistic is more extreme than the critical value, we reject H0
             - If the test statistic is not as extreme as the critical value, we do not reject H0
               Ex: critical values in a right-tailed test, a left-tailed test and a two-sided test


                                                                                                                                                                 18

## Page 19

Example: H-test using critical-values
μ is the average point grade of USA math students
Right tailed:     H0: μ=3 H1: μ>3
The critical value is the value tα such that the probability to the right of it is α.
In this example, for α =0.05, the critical value is  t0.05= 1.7613, the rejection region is shaded in red
That is, we reject the null hypothesis if the test statistic is greater than 1.7613.
If the value of the test statistic is 2.5,        we reject the null hypothesis in favour of H1: μ>3



                                                                                                                                           19

## Page 20

Bibliography
Review statistics:
•  https://openstax.org/details/books/introductory-statistics-2e/
•  https://openintro-ims.netlify.app/foundations-randomization
•  https://directory.doabooks.org/handle/20.500.12854/34734


                                                                                                            20
