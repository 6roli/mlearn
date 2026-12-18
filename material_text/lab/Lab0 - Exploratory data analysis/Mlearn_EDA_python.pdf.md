# Mlearn_EDA_python.pdf

## Page 1

MACHINE LEARNING FROM DATA


                                                               Exploratory data analysis



Index
1.      What is exploratory data analysis ...................................................................................................................... 2
2.      Histograms ......................................................................................................................................................... 2
3.      Measures of central tendency ............................................................................................................................ 3
4.      Measures of dispersion ...................................................................................................................................... 4
5.      Box-plots ............................................................................................................................................................ 5
6.      Scatter plots ....................................................................................................................................................... 6
7.      Distribution plots ............................................................................................................................................... 7
8.      z-scores .............................................................................................................................................................. 9
9.      Confidence interval ............................................................................................................................................ 9
10.          Hypothesis testing ....................................................................................................................................... 10












                                                                                   UPC- ETSETB – Master MET – MATT – Machine Learning from Data                                       1

## Page 2

1.   What is exploratory data analysis



Exploratory data analysis (EDA) is an approach to analyzing data sets to summarize their main characteristics,
often with visual methods. Exploratory data analysis was promoted by John Tukey to encourage statisticians to
explore the data, and possibly formulate hypotheses that could lead to new data collection and experiments [1].
The goal of EDA is to explore the data to reveal patterns and features that will help the analyst better understand,
analyze and model the data.
EDA is a collection of techniques for revealing information about the data and methods for visualizing them to see
what they can tell us about the underlying process that generated it. In most situations, exploratory data analysis
should precede confirmatory analysis (e.g., hypothesis testing, ANOVA, etc.) to ensure that the analysis is
appropriate for the data set.
Explanatory data analysis is majorly performed using the following methods:

     -    Univariate visualization: provides summary statistics for each feature in the dataset
     -    Multivariate visualization: is performed to understand interactions between features
     -    Dimensionality reduction:  to reduce the number of variables under consideration by obtaining a set of
          principal variables
     -    Cluster analysis: to find natural grouping and structure in data


Here we will only discuss the first two groups of methods, dimensionality reduction and clustering will be
addressed later in the course.




2.   Histograms

A histogram is a way to graphically represent the frequency distribution of a dataset. Histograms are a good way
to

     -    Summarize a dataset to understand general characteristics of the distribution such as shape, spread or
          location
     -    Suggest possible probabilistic models
     -    Determine unusual behavior

A frequency histogram is obtained by creating a set of bins or intervals that cover the range of the dataset and
counting the number of observations that fall into each bin. Usually bins do not overlap and have equal width.
A histogram may also be normalized to display relative frequencies. It then shows the proportion of observations
that fall into each bin, with the sum of the values equaling 1.

Example


                        import numpy as np
                        import matplotlib.pyplot as plt

                        # Fixing random state for reproducibility
                        np.random.seed(19680801)

                        mu, sigma = 100, 15
                        x = mu + sigma * np.random.randn(10000)

                        # the histogram of the data
                        n, bins, patches = plt.hist(x, 50, density=True, facecolor='g', alpha=0.75)


                        plt.xlabel('Smarts')
                        plt.ylabel('Probability')
                        plt.title('Histogram of IQ')

                                                               UPC- ETSETB – Master MET – MATT – Machine Learning from Data               2

## Page 3

plt.text(60, .025, r'$\mu=100,\ \sigma=15$')
                    plt.xlim(40, 160)
                    plt.ylim(0, 0.03)
                    plt.grid(True)
                    plt.show()










3. Measures of central tendency
Measures of central tendency locate a distribution of data along an appropriate scale.
The following functions calculate the measures of central tendency (scypi.stats):
gmean (geometric mean), hmean (harmonic mean), mean (arithmetic average), median (50th percentile), mode
(most frequent value), trim_mean (trimmed mean)

The average or mean is a simple and popular estimate of location. If the data sample comes from a normal
distribution, then the sample mean is also optimal (minimum variance unbiased estimator). Unfortunately,
outliers, data entry errors, or glitches exist in almost all real data. The sample mean is sensitive to these problems.
One bad data value can move the average away from the center of the rest of the data by an arbitrarily large
distance.
    •   Arithmetic average or mean = (x1 + x2 + … + xN) / N

The median and trimmed mean are two measures that are resistant (robust) to outliers. The median is the 50th
percentile of the sample, which will only change slightly if you add a large perturbation to any value. The idea
behind the trimmed mean is to ignore a small percentage of the highest and lowest values of a sample when
determining the center of the sample.

The geometric mean and harmonic mean, like the average, are not robust to outliers. They are useful when the
sample is distributed lognormal or heavily skewed.
The geometric mean is calculated as the N-th root of the product of all values, where N is the number of values
The geometric mean is appropriate when the data contains values with different units of measure, e.g. some
measure are height, some are dollars, some are miles, etc.
One common example of the geometric mean in machine learning is in the calculation of the so-called G-
Mean (geometric mean) metric that is a model evaluation metric that is calculated as the geometric mean of the
sensitivity and specificity metrics.


                                                      UPC- ETSETB – Master MET – MATT – Machine Learning from Data    3

## Page 4

The harmonic mean is calculated as the number of values N divided by the sum of the reciprocal of the values (1
over each value).

    •    Harmonic Mean = N / (1/x1 + 1/x2 + … + 1/xN)

The harmonic mean is the appropriate mean if the data is comprised of rates (the ratio between two quantities
with different measures).One common example of the use of the harmonic mean in machine learning is in the
calculation of the F-measure (also the F1-Measure or the Fbeta-Measure); that is a model evaluation metric that
is calculated as the harmonic mean of the precision and recall metrics.

The mode is the most common value in the data distribution.



Example

         Compute and compare measures of location for sample data that contains one outlier.

                       import scipy.stats as stats
                       import numpy as np
                       #define data
                       data = [1, 1, 1, 1, 1, 1, 100]
                       print('Mean: %3f' % np.mean(data))
                       print('Trimmed mean: %3f' % stats.trim_mean(data,0.15))
                       print('Median: %3f' % np.median(data))
                       print('Geometric mean: %3f' % stats.gmean(data))
                       print('Harmonic mean: %3f' % stats.hmean(data))

                       Mean: 15.142857
                       Trimmed mean: 1.000000
                       Median: 1.000000
                       Geometric mean: 1.930698
                       Harmonic mean: 1.164725

    In the example the mean (mean) is far from any data value because of the influence of the outlier. The geometric mean (gmean)
    and the harmonic mean (hmean) are influenced by the outlier, but not as significantly. The median (median) and trimmed mean
    (trim_mean) ignore the outlier value and describe the location of the rest of the data values.



4. Measures of dispersion

The purpose of measures of dispersion is to find out how spread out the data values are on the number line.
Another term for these statistics is measures of spread.

The following functions from scipy.stats calculate the measures of dispersion: iqr (interquantile range),
median_abs_deviation (median absolute deviation), moment (central moment of all orders), std
(standard deviation), var (variance)

The standard deviation and the variance are popular measures of spread that are optimal for normally distributed
samples. Neither the standard deviation nor the variance is robust to outliers. A data value that is separate from
the body of the data can increase the value of the statistics by an arbitrarily large amount.

The interquartile range (iqr) is the difference between the 75th and 25th percentile of the data. Since only the
middle 50% of the data affects this measure, it is robust to outliers.


Example:
         Compute and compare measures of dispersion for sample data that contains one outlier.

                       import scipy.stats as stats
                       import numpy as np
                       #define data
                       data = [1, 1, 1, 1, 1, 1, 100]
                       print('Interquantile range: %3f' % stats.iqr(data))
                       print('Median absolute deviation: %3f0' % stats.median_absolute_deviation(data))
                       print('Range: %3f' % np.ptp(data))
                       print('Standard deviation: %3f' % np.std(data))
                       print('Variance: %3f' %np.var(data))

                                                             UPC- ETSETB – Master MET – MATT – Machine Learning from Data           4

## Page 5

Interquantile range: 0.000000
                          Median absolute deviation: 0.0000000
                          Range: 99.000000
                          Standard deviation: 34.642784
                          Variance: 1200.122449


           The interquartile range (iqr) is the difference between the 75th and 25th percentile of the sample data, and is robust to
           outliers. The range (range) is the difference between the maximum and minimum values in the data, and is strongly
           influenced by the presence of an outlier. Both the mean absolute deviation (mad) and the standard deviation (std) are
           sensitive to outliers. However, the mean absolute deviation is less sensitive than the standard deviation.




Skewness

Skewness is a measure of the asymmetry of the data around the sample mean. If skewness is negative, the data
are spread out more to the left of the mean than to the right. If skewness is positive, the data are spread out
more to the right. The skewness of the normal distribution (or any perfectly symmetric distribution) is zero.

The skewness of a distribution is defined as

                                                                                               3
                                                                                   ⎡            ⎤
                                                                                E     x −µ
                                                                                     (        )
                                                                     µ3            ⎣⎢           ⎦⎥
                                                     Sk(x) =                 =
                                                                                      σ3
                                                                 µ2     µ2

where µ is the mean of           x and σis the standard deviation of                x. In Python the sample skewness of a dataset is

computed with scipy.stats.skew.


Kurtosis

Kurtosis is a measure of the “tailedness” of a distribution, or how outlier-prone a distribution is. For this measure,
higher kurtosis is the result of infrequent extreme deviations (or outliers), as opposed to frequent modestly sized
deviations.

The kurtosis of the normal distribution is 3. Distributions that are more outlier-prone than the normal distribution
have kurtosis greater than 3; distributions that are less outlier-prone have kurtosis less than 3.

The kurtosis of a distribution is defined as

                                                                                            4
                                                                                 ⎡            ⎤
                                                                              E     x −µ
                                                                                  (        )
                                                                     µ4          ⎣⎢           ⎦⎥
                                                        K(x) =
                                                                         2 =
                                                                                    σ4
                                                                   (µ2)

where µ is the mean of           x  and σis the standard deviation of               x.  It is common to compute            K(x) −    3, so that the
normal distribution has a value of 0.





5.   Box-plots
Box plots provide a visualization of summary statistics for sample data and contain the following features:

•    The tops and bottoms of each "box" are the 25th and 75th percentiles of the samples, respectively. The
     distances between the tops and bottoms are the interquartile ranges. You can compute the value of the
     interquartile range using iqr.



                                                                      UPC- ETSETB – Master MET – MATT – Machine Learning from Data                       5

## Page 6

•   The line in the middle of each box is the sample median. If the median is not centered in the box, it shows
    sample skewness. You can compute the value of the median using the median function.
•   The whiskers are lines extending above and below each box. Whiskers are drawn from the ends of the
    interquartile ranges to the furthest observations within the whisker length.
•   Observations beyond the whisker length are marked as outliers. By default, an outlier is a value that is more
    than 1.5 times the interquartile range away from the top or bottom of the box, but this value can be adjusted
    with additional input arguments. Outliers are displayed with a red + sign.
•   Notches display the variability of the median between samples. The width of a notch is computed so that box
    plots whose notches do not overlap (as above) have different medians at the 5% significance level. The
    significance level is based on a normal distribution assumption, but comparisons of medians are reasonably
    robust for other distributions. Comparing box-plot medians is like a visual hypothesis test, analogous to
    the t test used for means.

    Example:
                    import numpy as np
                    import matplotlib.pyplot as plt

                    # Fixing random state for reproducibility
                    np.random.seed(19680801)

                    # fake up some data
                    spread = np.random.rand(50) * 100
                    center = np.ones(25) * 50
                    flier_high = np.random.rand(10) * 100 + 100
                    flier_low = np.random.rand(10) * -100
                    data = np.concatenate((spread, center, flier_high, flier_low))
                    fig1, ax1 = plt.subplots()
                    ax1.set_title('Basic Plot')
                    ax1.boxplot(data)











6. Scatter plots
A scatter plot is a type of plot that shows the data as a collection of points. The position of a point depends on its
two-dimensional value, where each value is a position on either the horizontal or vertical dimension.
Matplotlib has a built-in function to create scatterplots called scatter().

                    import numpy as np
                    import matplotlib.pyplot as plt

                    # Create data
                    N = 500
                    x = np.random.rand(N)

                                                      UPC- ETSETB – Master MET – MATT – Machine Learning from Data    6

## Page 7

y = np.random.rand(N)
                           colors = (0,0,0)
                           area = np.pi*3

                           # Plot
                           plt.scatter(x, y, s=area, c=colors, alpha=0.5)
                           plt.title('Scatter plot pythonspot.com')
                           plt.xlabel('x')
                           plt.ylabel('y')
                           plt.show()










7.   Distribution plots

Distribution plots visually assess the distribution of sample data by comparing the empirical distribution of the
data with the theoretical values expected from a specified distribution. Use distribution plots in addition to more
formal hypothesis tests to determine whether the sample data comes from a specified distribution.

Cumulative distribution plots

An empirical cumulative distribution function (cdf) plot shows the proportion of data less than each x value, as a
function of x. The scale on the y-axis is linear; in particular, it is not scaled to any particular distribution. Empirical
cdf plots are used to compare data cdfs to cdfs for particular distributions.



Example:

           The following example compares the empirical cdf for a sample from a Rayleigh distribution with the cdf for the normal
           distribution.
                           import numpy as np              #import numpy with the alias np
                           import scipy.stats as ss
                           import matplotlib.pyplot as plt #import matplotlib.pyplot with the alias plt
                           from numpy.random import default_rng
                           # initialize a random seed
                           rng = default_rng(seed=1)

                           n= 100
                           data_rayleigh = rng.rayleigh(5, n)

                           npoints = 100
                           x = np.linspace(np.min(data_rayleigh),np.max(data_rayleigh),npoints)
                           ncdf = ss.norm.cdf(x,np.mean(data_rayleigh),np.std(data_rayleigh));
                           plt.plot(x,ncdf)
                           plt.hist(data_rayleigh, npoints,
                           density=True,histtype='step',cumulative=True,color='r')
                           plt.show()




                                                                        UPC- ETSETB – Master MET – MATT – Machine Learning from Data                         7

## Page 8

Quantile-quantile plots
Quantile-quantile plots are used to determine whether two samples come from the same distribution family.
They are scatter plots of quantiles computed from each sample, with a line drawn between the first and third
quartiles. If the data falls near the line, it is reasonable to assume that the two samples come from the same
distribution. The method is robust with respect to changes in the location and scale of either distribution.
In Python, scipy.stats.probplot can be used to calculate quantiles for a probability plot, and optionally show the
plot. This function generates a probability plot of sample data against the quantiles of a specified theoretical
distribution (the normal distribution by default).
Example:
         The following example generates a data sample with random numbers from the Rayleigh distribution and creates a
         quantile-quantile plot against the normal distribution.

                       import numpy as np
                       import scipy.stats as ss
                       import matplotlib.pyplot as plt
                       from numpy.random import default_rng
                       # initialize a random seed
                       rng = default_rng(seed=1)

                       n= 100
                       data_rayleigh = rng.rayleigh(5, n)

                       ss.probplot(data_rayleigh, plot=plt)
                       plt.title('Q-Q plot Rayleigh')
                       plt.show()













                                                               UPC- ETSETB – Master MET – MATT – Machine Learning from Data              8

## Page 9

8.   z-scores
For a random variable x with mean μ and standard deviation σ, the z-score of a value x is

                                                                  𝑧= (𝑥    −𝜇)
                                                                            𝜎

For sample data with mean 𝑋*and standard deviation S, the z-score of a data point x is

                                                                  𝑧= (𝑥    −𝑋*)
                                                                            𝑆

z-scores measure the distance of a data point from the mean in terms of the standard deviation. This is also called
standardization of data. The standardized data set has mean 0 and standard deviation 1, and retains the shape
properties of the original data set (same skewness and kurtosis).

You can use z-scores to put data on the same scale before further analysis. This lets you to compare two or more
data sets with different units.




9.   Confidence interval

A confidence interval is an estimated range of values with a specified probability of containing the true population
value of a parameter. Upper and lower bounds for confidence intervals are computed from the sample estimate
of the parameter and the known (or assumed) sampling distribution of the estimator. A typical assumption is that
estimates will be normally distributed with repeated sampling (as dictated by the Central Limit Theorem). Wider
confidence intervals correspond to poor estimates (smaller samples); narrow intervals correspond to better
estimates (larger samples).

Confidence interval for the mean:

Let’s assume we have samples randomly selected from a random process with unknown parameters (mean and
variance). We want to estimate the actual population mean μo, but we can only get the sample mean  𝑥 , a point
estimate (a single number). A confidence interval provides additional information about variability.

A confidence interval gives a range estimate of values: it takes into consideration variation in sample statistics
from sample to sample, it is based on all the observations from one sample and gives information about closeness
to unknown population parameters; it is stated in terms of a level of confidence-

Confidence Level quantifies the level of confidence that the interval will contain the unknown parameter ( μo ) a
percentage ( less than 100% ).

The level of significance, or “α” is the chance we take that the true population parameter is not contained in the
confidence interval. Therefore, a 95% confidence interval would have an “α” of 5%

If the population standard deviation σ is unknown, we can use the sample standard deviation (s). This introduces
extra uncertainty, since ‘s’ is variable from sample to sample.

Given a sample, we compute the statistic t , which follows a t-student distribution with n-1 degrees of freedom in
terms of the population mean, the sample mean, the sample standard deviation and the number of samples:
                                                                    n                          n
                                           x!µ0                 1                2       1                  2
                                      t=             ;     x=          xi;     s   =             (xi  !  x)
                                                                   "                         "
                                           s  /   n             n  i=1                n  !1   i=1


t follows a t-student distribution with n-1 degrees of freedom
For a level of significance α = 0.05

Let ta/2   be the value such that

                                                                    UPC- ETSETB – Master MET – MATT – Machine Learning from Data                     9

## Page 10

!=    Pr{t   " #t!/2}   =Pr{+t!/2     "t}
                                                  2
ta/2   is called the (t) critical value

Then
                                            P("t!/2   # t  #t!/2  )= 1"!

                                              $           x"µ0            %
                                            P   "t!/2  #           #t!/2    = 1"!
                                              &                           '
                                              (           s/    n         )

                                              $            s                       s   %
                                            P x   "t!/2        #µ0   #  x+t!/2           = 1"!
                                              &                                        '
                                              (             n                       n)


So we can state that the true mean value m0  is within this interval
                                                    "             s                s  #
                                                      x  $t!/2       ,x  +t!/2
                                                    %                                 &
                                                    '              n               n(

with (1-α)% = 95% confidence.




10. Hypothesis testing

Hypothesis testing is a common method of drawing inferences about a population based on statistical evidence
from a sample.

As an example, suppose someone says that at a certain time in the state of Massachusetts the average price of a
gallon of regular unleaded gas was $1.15. How could you determine the truth of the statement? You could try to
find prices at every gas station in the state at the time. That approach would be definitive, but it could be time-
consuming, costly, or even impossible.

A simpler approach would be to find prices at a small number of randomly selected gas stations around the state,
and then compute the sample average. Sample averages differ from one another due to chance variability in the
selection process. Suppose your sample average comes out to be $1.18. Is the $0.03 difference an artifact of
random sampling or significant evidence that the average price of a gallon of gas was in fact greater than $1.15?
Hypothesis testing is a statistical method for making such decisions.

Al hypothesis tests share the same basic terminology and structure:

A null hypothesis is an assertion about a population that you would like to test. It is "null" in the sense that it
often represents a status quo belief, such as the absence of a characteristic or the lack of an effect. It may be
formalized by asserting that a population parameter, or a combination of population parameters, has a certain
value. In the example given, the null hypothesis would be that the average price of gas across the state was $1.15.
This is written H0: µ = 1.15.

An alternative hypothesis is a contrasting assertion about the population that can be tested against the null
hypothesis. In the example given, possible alternative hypotheses are:

H1: µ ≠ 1.15 — State average was different from $1.15 (two-tailed test)

H1: µ > 1.15 — State average was greater than $1.15 (right-tail test)

H1: µ < 1.15 — State average was less than $1.15 (left-tail test)

To conduct a hypothesis test, a random sample from the population is collected and a relevant test statistic is
computed to summarize the sample. This statistic varies with the type of test, but its distribution under the null
hypothesis must be known (or assumed).


                                                                 UPC- ETSETB – Master MET – MATT – Machine Learning from Data                 10

## Page 11

The p-value of a test is the probability, under the null hypothesis, of obtaining a value of the test statistic as
extreme or more extreme than the value computed from the sample.

The significance level of a test is a threshold of probability α agreed to before the test is conducted. A typical
value of α is 0.05. If the p-value of a test is less than α, the test rejects the null hypothesis. If the p-value is greater
than α, there is insufficient evidence to reject the null hypothesis. Note that lack of evidence for rejecting the null
hypothesis is not evidence for accepting the null hypothesis. Also note that substantive "significance" of an
alternative cannot be inferred from the statistical significance of a test.

The significance level α can be interpreted as the probability of rejecting the null hypothesis when it is actually
true—a type I error. The distribution of the test statistic under the null hypothesis determines the probability α of
a type I error. Even if the null hypothesis is not rejected, it may still be false—a type II error. The distribution of
the test statistic under the alternative hypothesis determines the probability β of a type II error. Type II errors are
often due to small sample sizes. The power of a test, 1 – β, is the probability of correctly rejecting a false null
hypothesis.

Results of hypothesis tests are often communicated with a confidence interval. If the null hypothesis asserts the
value of a population parameter, the test rejects the null hypothesis when the hypothesized value lies outside the
computed confidence interval for the parameter.



Different hypothesis tests make different assumptions about the distribution of the random variable being
sampled in the data. These assumptions must be considered when choosing a test and when interpreting the
results.


To test the normality of a distribution we can use the following tests:

Shapiro-Wilk test

Tests whether a data sample has a Gaussian distribution.
Assumptions:
     •    Observations in each sample are independent and identically distributed (iid).

Interpretation:
     •    H0: the sample has a Gaussian distribution.
     •    H1: the sample does not have a Gaussian distribution.

The test statistic is [4]:



where 𝑥! is the i-th order statistic, i.e., i-th smallest number in the sample
𝑥 is the sample mean
the coefficients 𝑎! are given by



where C is the norm

and m is the vector of expected values of the order statistics of iid random variables sampled from the standard
normal distribution, and V is the covariance matrix of the normal order statistics.

The null hypothesis is that the population is normally distributed.

In Python: scipy.stats.shapiro

                                                               UPC- ETSETB – Master MET – MATT – Machine Learning from Data               11

## Page 12

Example

                        # Example of the Shapiro-Wilk Normality Test
                        from scipy.stats import shapiro
                        data = [0.873, 2.817, 0.121, -0.945, -0.055, -1.436, 0.360, -1.478, -
                        1.637, -1.869]
                        stat, p = shapiro(data)
                        print('stat=%.3f, p=%.3f' % (stat, p))
                        if p > 0.05:
                           print('Probably Gaussian')
                        else:
                           print('Probably not Gaussian')


                        stat=0.895, p=0.193
                        Probably Gaussian


Anderson Darling test

Anderson-Darling test for data coming from a particular distribution.

The Anderson-Darling test tests the null hypothesis that a sample is drawn from a population that follows a
particular distribution. For the Anderson-Darling test, the critical values depend on which distribution is being
tested against. This function works for normal, exponential, logistic, or Gumbel (Extreme Value Type I)
distributions.

Critical values provided are for the following significance levels:

          normal/exponential: 15%, 10%, 5%, 2.5%, 1%
          logistic: 25%, 10%, 5%, 2.5%, 1%, 0.5%

          Gumbel: 25%, 10%, 5%, 2.5%, 1%

If the returned statistic is larger than these critical values then for the corresponding significance level, the null
hypothesis that the data come from the chosen distribution can be rejected. The returned statistic is referred to
as ‘A2’ in the references [5] [6].

The test statistic is [6]
                                                            𝐴" = −𝑁     −𝑆
where
                                              #

                                       𝑆  = 1 (2𝑖     −1)   [𝑙𝑛𝐹(𝑌!) + 𝑙𝑛(1 −      𝐹(𝑌#&%&!))]
                                                     𝑁
                                             !$%
𝐹 is the cumulative distribution function of the specified distribution, and 𝑌! are the ordered data.

In Python: scipy.stats.anderson

                        # Example of the Anderson-Darling Normality Test
                        from scipy.stats import anderson
                        data = [0.873, 2.817, 0.121, -0.945, -0.055, -1.436, 0.360, -1.478, -
                        1.637, -1.869]
                        result = anderson(data)
                        print('stat=%.3f' % (result.statistic))
                        for i in range(len(result.critical_values)):
                           sl, cv = result.significance_level[i], result.critical_values[i]
                           if result.statistic < cv:
                              print('Probably Gaussian at the %.1f%% level' % (sl))
                           else:
                              print('Probably not Gaussian at the %.1f%% level' % (sl))

                        stat=0.424
                        Probably Gaussian at the 15.0% level
                        Probably Gaussian at the 10.0% level

                                                               UPC- ETSETB – Master MET – MATT – Machine Learning from Data               12

## Page 13

Probably Gaussian at the 5.0% level
                    Probably Gaussian at the 2.5% level
                    Probably Gaussian at the 1.0% level


11. References

[1] https://en.wikipedia.org/wiki/Exploratory_data_analysis
[2] Computational statistics handbook with Matlab, W. Martinez, A. Martinez, 2002.
[3] NumPy, SciPy documentation
[4] https://en.wikipedia.org/wiki/Shapiro-Wilk_test
[5] https://en.wikipedia.org/wiki/Anderson-Darling_test
[6] https://www.itl.nist.gov/div898/handbook/eda/section3/eda35e.htm













                                                       UPC- ETSETB – Master MET – MATT – Machine Learning from Data    13
