# Mlearn_lab0_report_python.docx

MACHINE LEARNING FROM DATA

Lab Session 0 – Exploratory data analysis

Purpose and analytical workflow

This report follows a progression from exploring the shape of data to quantifying uncertainty and assessing distributional assumptions. The synthetic distributions provide a reference for recognising normality, skewness and tail behaviour. The Iris dataset then shows how these ideas help compare species and identify useful features for classification.

Q1 summarises the main findings. Q2 uses histograms to reveal distribution shape, cumulative distribution functions (CDFs) to compare accumulated probabilities, and normal Q-Q plots to inspect departures from Gaussian quantiles. These views complement one another: a roughly symmetric histogram alone does not establish normality.

Q3 quantifies the visual observations using skewness and excess kurtosis. Q4 uses boxplots to compare medians, spread and potential outliers across species. Q5 examines pairwise relationships and class overlap, linking exploratory analysis to feature selection and classification.

Q6 moves from description to inference: confidence intervals quantify uncertainty in each species’ mean sepal length. Q7 then uses Shapiro-Wilk and Anderson-Darling tests to assess Gaussian assumptions for every feature–species combination at two significance levels. The tests support the graphical analysis, but failure to reject normality is not proof of normality.

The overall findings are that petal measurements separate setosa clearly from the other species, while versicolor and virginica overlap. Sepal length is reasonably compatible with a Gaussian model within each class. Setosa petal width shows the clearest departure from normality. Visual differences between classes, confidence intervals for means and normality tests answer different questions and should not be treated as interchangeable evidence.

Contents

Purpose and analytical workflow	1

Q1. Briefly describe the conclusions of your analysis (you can insert plots)	4

Q2. For each class and each feature, analyze histograms, cdfs and normal plots. Can we assume a Gaussian distribution for any of the features?	5

Q3. Analyze kurtosis and skewness values for each feature and class.	9

Q4. Analyze boxplots by feature. Are there ‘significant’ differences between the classes?	11

Q5. Analyze the scatter plot. Are features related in any way? What can you say about the separability of the classes?	12

Q6. Choose one feature (among the four available), write the code to compute the feature mean and confidence intervals at confidence levels 95%, 99% and 99.9% for the three classes.	13

Q7. Write the code to conduct the following hypothesis tests, using the Shapiro-Wilk test and the Anderson Darling test, for all the features K and classes J.	14

List of figures

Figure 5. Histograms and kernel density estimates for the four synthetic distributions. Reproduced from lab0_1 with the original random seed of 1. The smooth curves are density estimates, not fitted normal curves.	4

Figure 6. Histograms for every feature–species combination. Source: lab0_2.	6

Figure 7. Empirical CDFs in red and normal CDFs with estimated means and standard deviations in blue. Source: lab0_2.	7

Figure 8. Normal Q-Q plots for every feature–species combination. Source: lab0_2.	8

Figure 9. Skewness and excess kurtosis: code and saved outputs from lab0_2. The numerical values match the preceding table.	10

Figure 10. Boxplots of petal width, sepal length and sepal width by species. Source: lab0_2, with labels translated into English.	11

Figure 11. Boxplot of petal length by species, completing the comparison of all four features. Source: lab0_2.	11

Figure 12. Pairplot of the four features, coloured by species. Source: lab0_2.	12

Figure 13. Code and output for the confidence intervals in Q6, using the lab0_3 calculation with English labels. Displayed results are rounded to four decimal places.	13

Figure 14. Shapiro-Wilk statistics, p-values and decisions for all feature–species combinations. Source calculation: lab0_3; labels are translated into English.	15

Figure 15. Anderson-Darling statistics, critical values and decisions for all feature–species combinations. Source calculation: lab0_3; labels are translated into English.	17

Q1. Briefly describe the conclusions of your analysis (you can insert plots)

For the synthetic data, the normal distribution is symmetric and its Q-Q plot follows the reference line closely. The uniform distribution is also symmetric, but is bounded and has lighter tails. The Laplace distribution has a sharper peak and heavier tails than the normal distribution. The Rayleigh distribution is positively skewed. Symmetry alone therefore does not imply normality; the tails, CDFs and Q-Q plots must also be considered.

Iris contains 150 observations, 50 per species, four numerical features measured in centimetres and no missing entries. Petal measurements clearly separate setosa from the other species, whereas versicolor and virginica overlap. Sepal measurements provide weaker separation. Normality should be assessed separately for each feature and species because the pooled distribution mixes populations with different means.

Figure 1. Histograms and kernel density estimates for the four synthetic distributions. Reproduced from lab0_1 with the original random seed of 1. The smooth curves are density estimates, not fitted normal curves.

Blue line represents the gaussian cdf for estimated mean and variance from the given distribution.

Red line is the empirical cdf-

For the Normal distribution, we can confirm it matches perfectly the empirical with the gaussian theoretical.

For the uniform we can see that the empiral cdf is a straight line in contrast with the  theoretical gaussian curves.

Laplace CDF is more similar to the guassian than the uniform, however the first (red) curve rises after the blue one (lower probability for P(X<=x) for low x values) and the second (red) curve flattens after as well (higher increase of the cumulative probability when x increases).

Laplace CDF shows that the when x values are around x=0 it increase significantly the CDF, and when they are away in the left direction it decreases significantly as well.

Rayleigh distribution has a CDF inverse to the Laplace, empirical red curve rises before the Gaussian’s blue curve, indicating CDF increases for lower values of x, and shows how the CDF meet again at around 10; from then the Rayleigh flattens out before  the gaussian as it has already reached top probabilities for that Quantile.

Kurtosis:

Normal “tailedness” represent a value of 0. Excess fat tailedness >0  like in Laplace and Rayleigh, wherease Uniform has less tails than the rest (more square-looking).

Skewness:

Most represent symmetric values (close to 0 ) except for Rayleigh which shows:

Rayleigh  clearly right tailed as it has high positive values for skewness

Quantile – Quantile plots show for a theoretical quantile what is the empirical quantile observed for each distribution.

For the Normal it follows a straight linear progression. We will use this line to compare the other Q-Q plots.

In the Uniform case we se that towards the middle it behaves like the gaussian case, however, as x decreases, ordered values stay in a fixed limit which is higher than the Quantiles given for the gaussian case.

In the Laplace case, we observe the opposite in the extremes. For low theoretical values of x lower empirical values are obtained with respect to the gaussian, indicating fatter tails than the gaussian as the get to more values for the same Quantile.

The raighleigh distribution Q-Q plot is similar to the uniform for low theoretical quantiles (indicating little to no tails) and follows the Laplace shape for higher Quantiles showing it has more tails as for higher x and same Quantile to the gaussian, higher Values of x are observed.

Q2. For each class and each feature, analyze histograms, cdfs and normal plots. Can we assume a Gaussian distribution for any of the features?

Histograms reveal shape and spread; CDFs compare empirical cumulative frequencies with a normal distribution having the estimated mean and standard deviation; in normal Q-Q plots, points close to a straight line indicate compatibility with normality. The curves drawn by sns.histplot(..., kde=True) are kernel density estimates, not Gaussian fits. With 50 observations per class and rounded measurements, steps and repeated values are expected.

| Feature | Setosa | Versicolor | Virginica |
| sepal_length | Approximately symmetric; nearly linear Q-Q plot. | Approximately normal shape; Q-Q points close to the line. | Good central fit with some tail deviations. |
| sepal_width | Nearly symmetric, with tail deviations. | Moderate negative skew; a plausible visual normal approximation. | Moderate positive skew and tail deviations. |
| petal_length | Symmetric, with repeated values and somewhat heavier tails. | Negative skew and a lower-tail deviation. | Positive skew and small Q-Q deviations. |
| petal_width | Clear positive skew and non-linear Q-Q pattern; normality is implausible. | Nearly symmetric, but visual plausibility is not supported by the 5% tests in Q7. | Nearly symmetric but flatter; the normal fit is less clear. |

A Gaussian approximation is particularly reasonable for sepal_length in all three species. Setosa petal_width is the least compatible case. The visual assessment is provisional: Q7 formally checks these impressions and detects some departures that are not obvious from symmetry alone.

Figure 2. Histograms for every feature–species combination. Source: lab0_2.

Figure 3. Empirical CDFs in red and normal CDFs with estimated means and standard deviations in blue. Source: lab0_2.

Figure 4. Normal Q-Q plots for every feature–species combination. Source: lab0_2.

Alguna obersvación de los Q-Q:
sepal length in Iris setosa	very similar to gaussian q-q however it contains lower ordered values for low quantiles indicating some left tail

Clear shapes:

petal length for setosa --> Laplace shape (meaning fat tails, will show high kurtosis to back this information in Q3)

Petal length for versicolor --> Rayleight*-1 (left tailed)

petal length for virginica --> Rayleigh

petal width for Setosa --> Ray

Luego hay algunos que fluctuan, al final por ejemplo:

Versicolo petal width tiene low values for low values indicando tail pero si tiras aun mas a low values los ordered values incrementan respecto a los de la gaussiana.

entonces eso como se dibujaría? pues creo que acabaría antes el límite de rango pero antes de llegar a ese limite ha no se tengo que pensar un poco esto

me da palo ahora

Q3. Analyze kurtosis and skewness values for each feature and class.

Fisher’s excess kurtosis uses zero as the normal reference: positive values indicate heavier tails and negative values indicate lighter tails. Kurtosis does not simply measure distribution width. Positive skewness indicates a longer right tail and negative skewness a longer left tail. The values below are those calculated by pandas in the notebook; its estimators include finite-sample bias corrections.

| Species | Feature | Skewness | Excess kurtosis |
| setosa | sepal_length | 0.120 | -0.253 |
| setosa | sepal_width | 0.107 | 0.889 |
| setosa | petal_length | 0.072 | 1.032 |
| setosa | petal_width | 1.197 | 1.566 |
| versicolor | sepal_length | 0.105 | -0.533 |
| versicolor | sepal_width | -0.363 | -0.366 |
| versicolor | petal_length | -0.607 | 0.048 |
| versicolor | petal_width | -0.031 | -0.410 |
| virginica | sepal_length | 0.118 | 0.033 |
| virginica | sepal_width | 0.366 | 0.706 |
| virginica | petal_length | 0.549 | -0.154 |
| virginica | petal_width | -0.129 | -0.602 |

Setosa: sepal_length is approximately symmetric (0.120), with excess kurtosis close to zero (−0.253). sepal_width and petal_length are also nearly symmetric, but have positive excess kurtosis (0.889 and 1.032). petal_width stands out for positive skewness (1.197) and high excess kurtosis (1.566), consistent with its poor normal Q-Q fit.

Versicolor: sepal_length and petal_width are nearly symmetric, with moderately negative excess kurtosis. sepal_width is negatively skewed (−0.363), while petal_length has the strongest negative skewness in this class (−0.607), despite excess kurtosis close to zero (0.048).

Virginica: sepal_length is closest to the moments of a normal distribution (skewness 0.118; excess kurtosis 0.033). sepal_width has positive skewness and excess kurtosis. petal_length is positively skewed (0.549). petal_width is nearly symmetric but has lighter tails (−0.602). These values alone cannot establish or rule out normality.

Figure 5. Skewness and excess kurtosis: code and saved outputs from lab0_2. The numerical values match the preceding table.

Q4. Analyze boxplots by feature. Are there ‘significant’ differences between the classes?

| Feature | Setosa median | Versicolor median | Virginica median |
| sepal_length | 5.00 | 5.90 | 6.50 |
| sepal_width | 3.40 | 2.80 | 3.00 |
| petal_length | 1.50 | 4.35 | 5.55 |
| petal_width | 0.20 | 1.30 | 2.00 |

The clearest visual differences occur in petal_length and petal_width: setosa has much smaller values and is separated from the other classes. Its petal_length ranges from 1.0 to 1.9 cm, compared with 3.0–5.1 cm for versicolor and 4.5–6.9 cm for virginica. The latter two species have some overlapping values, although their medians and boxes are separated.

For sepal_length, medians increase from setosa to versicolor and virginica, but overlap is greater. For sepal_width, setosa has the highest median and versicolor the lowest; boxes and ranges overlap. Points beyond 1.5 times the interquartile range from the quartiles are potential outliers, not necessarily errors. These are descriptive differences: boxplots alone do not establish statistical significance or replace a between-class test.

Figure 6. Boxplots of petal width, sepal length and sepal width by species. Source: lab0_2, with labels translated into English.

Figure 7. Boxplot of petal length by species, completing the comparison of all four features. Source: lab0_2.

Q5. Analyze the scatter plot. Are features related in any way? What can you say about the separability of the classes?

In the full dataset, petal_length and petal_width have a very strong positive correlation (r = 0.963). sepal_length is also positively correlated with petal_length (r = 0.872) and petal_width (r = 0.818). The correlation between sepal_length and sepal_width is weak (r = −0.109). These pooled correlations reflect, in part, differences between species and do not imply causation.

The sepal scatter plot shows considerable overlap, particularly between versicolor and virginica. In plots involving petal measurements, setosa forms a clearly separate cluster. Versicolor and virginica are easier to distinguish using petal measurements, but still share a region of values. The two petal features are therefore the most informative candidates for classification among the features examined.

Figure 8. Pairplot of the four features, coloured by species. Source: lab0_2.

Create a new Colab Notebook: Mlearn_lab0_3.ipynb.

Q6. Choose one feature (among the four available), write the code to compute the feature mean and confidence intervals at confidence levels 95%, 99% and 99.9% for the three classes.

Feature selected: sepal_length.

Class 1 is Iris-setosa, class 2 is Iris-versicolor and class 3 is Iris-virginica. This feature is selected because it provides a reasonable normal approximation in all three classes. Each class contains n = 50 observations.

With unknown population standard deviation, the two-sided Student interval is mean ± t(1 − α/2, 49) × s/√50, where s is the sample standard deviation calculated with ddof=1. The calculation assumes independent observations and approximate within-class normality. All values are in centimetres.

| Species | Mean | CI at 95% | CI at 99% | CI at 99.9% |
| setosa | 5.0060 | [4.9058, 5.1062] | [4.8724, 5.1396] | [4.8315, 5.1805] |
| versicolor | 5.9360 | [5.7893, 6.0827] | [5.7404, 6.1316] | [5.6805, 6.1915] |
| virginica | 6.5880 | [6.4073, 6.7687] | [6.3470, 6.8290] | [6.2732, 6.9028] |

Intervals widen as the confidence level increases. Setosa has the lowest estimated mean and virginica the highest. A 95% confidence interval is produced by a procedure that would cover the population mean in approximately 95% of repeated samples. It does not contain 95% of individual flowers. These intervals estimate means, not ranges of individual measurements.

Figure 9. Code and output for the confidence intervals in Q6, using the lab0_3 calculation with English labels. Displayed results are rounded to four decimal places.

Q7. Write the code to conduct the following hypothesis tests, using the Shapiro-Wilk test and the Anderson Darling test, for all the features K and classes J.

Null hypothesis : Feature K from class J comes from a Gaussian distribution at the significance level α

For each test complete the corresponding table with the decisions (acceptance/rejection) for the null hypothesis H0 (feature Gaussianity), and the p-value or the critical and statistic values, respectively, for α = 0,05 and α = 0,01

Explain the meaning of the p-value / critical value and interpret the results accordingly.

For each feature and class, H0 states that the data come from a normal distribution; H1 states that they do not. The levels α = 0.05 and α = 0.01 are assessed separately. “Do not reject” is used instead of “accept”, since a non-significant result does not prove H0.

Table for Shapiro-Wilk test

For Shapiro-Wilk, the p-value is the probability, under H0, of obtaining a test statistic at least as inconsistent with normality as the observed one. Reject H0 when p < α. The p-value is not the probability that H0 is true.

| Species | Feature | p-value | α = 0.05 | α = 0.01 |
| setosa | sepal_length | 0.459513 | Do not reject | Do not reject |
| setosa | sepal_width | 0.204657 | Do not reject | Do not reject |
| setosa | petal_length | 0.054650 | Do not reject | Do not reject |
| setosa | petal_width | 0.000002 | Reject | Reject |
| versicolor | sepal_length | 0.464737 | Do not reject | Do not reject |
| versicolor | sepal_width | 0.337995 | Do not reject | Do not reject |
| versicolor | petal_length | 0.158478 | Do not reject | Do not reject |
| versicolor | petal_width | 0.027278 | Reject | Do not reject |
| virginica | sepal_length | 0.258315 | Do not reject | Do not reject |
| virginica | sepal_width | 0.180896 | Do not reject | Do not reject |
| virginica | petal_length | 0.109775 | Do not reject | Do not reject |
| virginica | petal_width | 0.086954 | Do not reject | Do not reject |

Figure 10. Shapiro-Wilk statistics, p-values and decisions for all feature–species combinations. Source calculation: lab0_3; labels are translated into English.

Table for Anderson Darling test

Anderson-Darling compares the empirical distribution with a normal distribution whose parameters are estimated from the sample, giving particular weight to the tails. Reject H0 when A² exceeds the critical value for the selected level. Critical values are not p-values. With n = 50, SciPy gives the same thresholds for every group.

| Species | Feature | A² | Critical 5% | Critical 1% | 5% | 1% |
| setosa | sepal_length | 0.4080 | 0.740 | 1.019 | Do not reject | Do not reject |
| setosa | sepal_width | 0.5635 | 0.740 | 1.019 | Do not reject | Do not reject |
| setosa | petal_length | 1.0111 | 0.740 | 1.019 | Reject | Do not reject |
| setosa | petal_width | 4.3070 | 0.740 | 1.019 | Reject | Reject |
| versicolor | sepal_length | 0.3608 | 0.740 | 1.019 | Do not reject | Do not reject |
| versicolor | sepal_width | 0.5598 | 0.740 | 1.019 | Do not reject | Do not reject |
| versicolor | petal_length | 0.5551 | 0.740 | 1.019 | Do not reject | Do not reject |
| versicolor | petal_width | 0.9569 | 0.740 | 1.019 | Reject | Do not reject |
| virginica | sepal_length | 0.5516 | 0.740 | 1.019 | Do not reject | Do not reject |
| virginica | sepal_width | 0.6182 | 0.740 | 1.019 | Do not reject | Do not reject |
| virginica | petal_length | 0.6090 | 0.740 | 1.019 | Do not reject | Do not reject |
| virginica | petal_width | 0.7388 | 0.740 | 1.019 | Do not reject | Do not reject |

Shapiro-Wilk at 5% rejects normality for petal_width in setosa and versicolor. At 1%, it rejects only petal_width in setosa. All other feature–species combinations are not rejected at the corresponding levels.

Anderson-Darling at 5% rejects normality for petal_length in setosa and petal_width in setosa and versicolor. At 1%, it rejects only petal_width in setosa. All remaining combinations are not rejected at the corresponding levels.

Setosa petal_width is the clearest non-normal case, consistent with its skewness and Q-Q plot. Differences between tests reflect their different sensitivities to distributional departures. Results should be read alongside the plots, accounting for the 50 observations per class and ties caused by rounding. These are individual tests without a multiple-comparison correction.

Figure 11. Anderson-Darling statistics, critical values and decisions for all feature–species combinations. Source calculation: lab0_3; labels are translated into English.
