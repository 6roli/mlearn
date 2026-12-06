# Mlearn_lab1_report_estudio.pdf

## Page 1

Lab 1
MAP and Gaussian data

Complete study report

All twelve report questions, their code, execution results, figures and explanations are
collected here. Every question has its own figures and a reference to the relevant original
notebook subsections.

Reading order: notebook reference → question → code → results → figures → explanation.
Run the common setup and then Q1–Q12 in one Python session to reproduce the
experiments.

LC = LDA · QC = QDA · Notebook 1: independent TEST evaluation · Notebook 2: TRAIN evaluation ·
Seeds: 5

CONTENTS

                                                   7. Q7 QPSK with common correlation 1. Q1 Covariance eigenvalues
                                                   8. Q8 Comparing the common covariances 2. Q2 Error versus SNR
                                                   9. Q9 Different class covariances 3. Q3 Confusion matrices
                                             10. Q10 Theoretical and sample eigenvalues 4. Q4 ROC curves
                                             11. Q11 Cluster shape and decision regions 5. Q5 Mahalanobis distance
                                             12. Q12 One class with much larger variance 6. Q6 QPSK with zero correlation


Question numbering follows Mlearn_lab1_report.docx. The Q8 cross-reference is corrected using the guide.
Added study plots are explicitly labelled; they do not replace the required experiment results.





Lab 1  | Study report                                                                                               1

## Page 2

Common setup and notebook map

A Gaussian class is described by a mean μ ​k and covariance C ​k. MAP predicts the class with
the highest posterior probability:

               k = arg max ​P(k ∣ x),    P(k ∣x) ∝p(x ∣k)P(k).
                                k

LDA assumes a common covariance and gives linear boundaries. QDA estimates one
covariance per class and allows quadratic boundaries. Class priors are equal here because all
classes have equal sample sizes.

Notebook 1: Mlearn_lab1_1.ipynb, Part 1, two classes and three features. Main report
questions: Q2–Q5. Notebook 2: Mlearn_lab1_2.ipynb, Part 2, four QPSK classes and two
features. Main questions: Q6–Q12; Q1 provides its eigenvalue theory.

Run these imports once. All functions used later are included in full.


  import numpy as np
  import matplotlib.pyplot as plt
  from scipy.linalg import eigvals
  from sklearn.discriminant_analysis import (
      LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis)
  from sklearn.metrics import (
      accuracy_score, confusion_matrix, roc_auc_score, RocCurveDisplay)
  from matplotlib.colors import ListedColormap

Code provenance. The notebook workflow is reorganised into functions for the required runs.
The new eigenvalue code is identified in Q10; the Mahalanobis mean correction is identified in
Q5. Plotting meshes are limited to 300 × 300, without changing training or error computation.

Evaluation. Notebook 1 uses 2000 TRAIN samples and 2000 new TEST samples. Notebook
2 trains and evaluates on the same 4000 samples. A low TRAIN error does not guarantee a
low error on new data. An error of 0.01 means 1%.

Labels and references. Binary classes use labels 0 and 1. QPSK code labels 0–3 are shown
as classes 1–4. Original cell numbers are one-based and refer to the supplied notebooks, not
to execution counters. Headings such as “Decision boundaries for the lineal model” retain the
notebook's original wording.





Lab 1  | Study report                                                                                               2

## Page 3

Q1 Covariance eigenvalues


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
1. Data generation → Parameter initialization; covariance construction in original cell 10. This is a theoretical
preparation question, applied directly in Q10 and Q11; it is not a separate exercise cell in the supplied
notebook.

                                     σ2     ρ                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    ​                                                                                                                                ​                                                                                                                              ​  as functions of ρ and σ2 .Derive the eigenvalues of C =                                    2                      (1ρ  1)

CODE


  # Q1 is theoretical; this code checks one numerical example.
  sigma2, rho = 0.05, 0.5
  C = sigma2/2 * np.array([[1, rho], [rho, 1]])
  theoretical = np.sort(sigma2/2 * np.array([1-rho, 1+rho]))
  print("Eigenvalues from the formula:", theoretical)
  print("Eigenvalues of the matrix:", np.linalg.eigvalsh(C))

  # ADDED STUDY FIGURE: a one-standard-deviation contour, not sample data.
  from matplotlib.patches import Ellipse
  fig, ax = plt.subplots(figsize=(5.5, 4.5))
  values, vectors = np.linalg.eigh(C)
  major = vectors[:, -1]
  angle = np.degrees(np.arctan2(major[1], major[0]))
  ax.add_patch(Ellipse((0,0), 2*np.sqrt(values[-1]),
      2*np.sqrt(values[0]), angle=angle, fill=False, lw=2, color="tab:blue"))
  for j, value in enumerate(values):
      axis = np.sqrt(value)*vectors[:, j]
      ax.arrow(0,0,axis[0],axis[1],width=.0015,length_includes_head=True)
  ax.set(xlim=(-.24,.24),ylim=(-.24,.24),aspect="equal",
         xlabel="Feature 1",ylabel="Feature 2",
         title="Theoretical covariance ellipse: rho = 0.5")
  ax.grid(alpha=.2)
  fig.tight_layout()
  plt.show()


RESULTS

Eigenvalues from the formula: [0.0125 0.0375]
Eigenvalues of the matrix: [0.0125 0.0375]





Lab 1  | Study report                                                                                               3

## Page 4

FIGURES





   ADDED THEORY FIGURE. Covariance ellipse for sigma² = 0.05 and rho = 0.5; arrows show principal
                               semiaxes. No random samples are plotted.

EXPLANATION

The mean locates a Gaussian class centre; its covariance determines spread and orientation.
Eigenvalues are variances along the principal directions. Set the characteristic determinant to
zero:

                                   σ2        2    σ 2 ρ  2





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             ​                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       ​                   det(C −λI) =   −λ  −     = 0.                      ( 2   )  ( 2 )

Therefore,

                           σ2                 σ2





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    ​                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        ​                           =     ​(1 − ρ).                  λ +               =     ​(1 + ρ),    λ −
                           2                 2
The corresponding eigenvectors are (1, 1)/   ​2 and (1, −1)/   ​2. Equal eigenvalues give a
circle. Positive correlation stretches the ellipse along (1, 1) ; negative correlation along
(1, −1) . The covariance is positive definite when σ 2 > 0 and ∣ρ∣< 1 .

Read the figure: it is a theoretical one-standard-deviation contour, not a cloud of sampled
points. Each semiaxis is proportional to    ​λ, not λ . The code checks an example; the
derivation above is the answer to Q1.





Lab 1  | Study report                                                                                               4

## Page 5

Q2 Error versus SNR


NOTEBOOK REFERENCE
Notebook 1 · Part 1: Linear and quadratic discriminant classifiers on Gaussian data
1. Data generation → Parameter initialization / Dataset generation; 3. Linear and Quadratic Discriminant
Analysis → Fit and evaluate a linear and a quadratic classifier → Performance on a fresh test set → Test Set
Generation / Test Set Performance and ROC curves. Main code: original cells 7–15, 28, 35 and 37.
Histograms and Scatter plots provide supporting context, but the reported error comes from TEST.

Create a table with the error probabilities obtained by the linear classifier (LC) and
quadratic classifier (QC) on the TEST set for SNR = 3, 0, −3 and −10 dB. Discuss
the results.

CODE


  # Notebook 1 flow, reorganised to repeat the requested SNR values.
  def run_binary(snr_db):
      rng = np.random.default_rng(5)
      shuffle_rng = np.random.RandomState(5)
      means = 0.5*np.array([[1,1,1],[-1,-1,-1]])/np.sqrt(3)
      C = (0.25 / 10**(snr_db/10) / 3)*np.eye(3)
      y = np.repeat([0,1], 1000)
      def generate():
          X = np.vstack([rng.multivariate_normal(m,C,1000) for m in means])
          order = shuffle_rng.permutation(len(X))
          return X[order], y[order]
      X_train, y_train = generate()
      X_test, y_test = generate()  # New samples: independent of TRAIN.
      models = {
          "LDA": LinearDiscriminantAnalysis(store_covariance=True),
          "QDA": QuadraticDiscriminantAnalysis(store_covariance=True)}
      r = {"X_test":X_test,"y_test":y_test,"models":models,
           "error":{},"cm":{},"auc":{}}
      for name, model in models.items():
          model.fit(X_train,y_train)
          predicted = model.predict(X_test)
          r["error"][name] = 1-accuracy_score(y_test,predicted)
          r["cm"][name] = confusion_matrix(y_test,predicted)
          r["auc"][name] = roc_auc_score(y_test,model.decision_function(X_test))
      return r

  binary_results = {s:run_binary(s) for s in [3,0,-3,-10]}
  for s,r in binary_results.items():
      print(s,"dB | TEST errors:",r["error"])

  # ADDED STUDY FIGURE: plot the same errors tabulated for the report.
  snrs = sorted(binary_results)
  fig, ax = plt.subplots(figsize=(6,4))
  for name in ["LDA","QDA"]:
      ax.plot(snrs,[100*binary_results[s]["error"][name] for s in snrs],
              "o-",label=name)
  ax.set(xlabel="SNR (dB)",ylabel="TEST error (%)",title="Error versus SNR")
  ax.set_xticks(snrs)
  ax.grid(alpha=.25)
  ax.legend()
  fig.tight_layout()
  plt.show()




Lab 1  | Study report                                                                                               5

## Page 6

RESULTS


 TEST SNR          LDA error                  QDA error

 3 dB                  0.00950 (0.950%)                    0.01000 (1.000%)

 0 dB                  0.04250 (4.250%)                    0.04250 (4.250%)

 -3 dB                  0.11100 (11.100%)                    0.11100 (11.100%)

 -10 dB                 0.28900 (28.900%)                   0.29250 (29.250%)

FIGURES





 ADDED STUDY PLOT. TEST error rates from the four Q2 executions; no additional SNR values were tested.

EXPLANATION

Each class has 1000 TRAIN samples and another 1000 independent TEST samples. The
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         ​            dB ​/10means remain one unit apart. The conversion is SNR lin = 10SNR        . Lower SNR
increases noise variance and class overlap, raising the error from about 1% to 29%.

The classes share an isotropic covariance, so the population MAP boundary is linear. LDA
matches this assumption. QDA estimates two different covariance matrices without a
systematic advantage here; small differences reflect finite-sample estimation, not evidence of
statistical superiority from a single seed.

Why linear versus quadratic? Ignoring constants common to all classes, the Gaussian
discriminant is

                     1                                1





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ​             g k ​(x) = −                           log ∣C k ​∣−                                         μ k ​) + log P(k).                                                ​(x − μ k ​) T C k−1 ​(x −                     2          2

When covariances are identical, quadratic terms in x cancel when comparing classes.
Otherwise they generally remain. Read the code: fit uses only TRAIN; predict and the
reported errors use only TEST. The graph plots the same errors as the table.





Lab 1  | Study report                                                                                               6

## Page 7

Q3 Confusion matrices


NOTEBOOK REFERENCE
Notebook 1 · Part 1: Linear and quadratic discriminant classifiers on Gaussian data
3. Linear and Quadratic Discriminant Analysis → Performance on a fresh test set → Test Set Performance
and ROC curves, original cell 37. Reuses the data and fitted models prepared for Q2.

Include the TEST confusion matrices obtained by both classifiers for SNR = −3
and −10 dB. Discuss the results.

CODE


  # Reuse Q2: rows are true classes; columns are predicted classes.
  fig, axes = plt.subplots(2,2,figsize=(8,6))
  for row,s in enumerate([-3,-10]):
      for col,name in enumerate(["LDA","QDA"]):
          M = binary_results[s]["cm"][name]
          print(s,"dB",name,"TEST",M,sep="\n")
          ax = axes[row,col]
          ax.imshow(M,cmap="Blues",vmin=0,vmax=1000)
          for i in range(2):
              for j in range(2):
                  ax.text(j,i,str(M[i,j]),ha="center",va="center",
                          color="white" if M[i,j]>600 else "black")
          ax.set(xticks=[0,1],yticks=[0,1],xlabel="Predicted class",
                 ylabel="True class",title=f"{name} - SNR {s} dB")
  fig.tight_layout()
  plt.show()


RESULTS

SNR -3 dB
Rows: true class. Columns: predicted class.

LDA                           QDA

 True / pred.              0          1              True / pred.              0          1

 0                      881        119          0                      881        119

 1                      103        897          1                      103        897

SNR -10 dB
Rows: true class. Columns: predicted class.

LDA                           QDA

 True / pred.              0          1              True / pred.              0          1

 0                      708        292          0                      702        298

 1                      286        714          1                      287        713





Lab 1  | Study report                                                                                               7

## Page 8

FIGURES





  TEST confusion matrices: −3 dB in the top row, −10 dB in the bottom row. Colours share the same 0–1000
                                             count scale.

EXPLANATION

Rows are true classes; columns are predicted classes. Each row sums to 1000. Diagonal
entries are correct predictions; off-diagonal entries are mistakes. At −3 dB both models make
222 errors out of 2000; at −10 dB LDA makes 578 and QDA 585. Lower SNR increases
overlap and errors in both classes.

Recover the error in Q2 directly from each matrix:

                                    tr(M)





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                ​                              Pe = 1 −                       ​.




                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ​                                                                                                                                ​                                          ∑i,j M ij

Taking class 1 as positive: TN = M 00                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         ​, FP = M 01                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 ​, FN = M 10                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             ​ and TP = M11 . The heatmaps
use a common 0–1000 scale, so colours are comparable across the four panels.





Lab 1  | Study report                                                                                               8

## Page 9

Q4 ROC curves


NOTEBOOK REFERENCE
Notebook 1 · Part 1: Linear and quadratic discriminant classifiers on Gaussian data
3. Linear and Quadratic Discriminant Analysis → Performance on a fresh test set → Test Set Performance
and ROC curves, original cell 38. Plot the ROC curves (on the training set), original cell 30, is background
only: this question requires TEST curves.

Include the TEST ROC curves obtained by both classifiers for SNR = −3 and −10
dB. Discuss the results.

CODE


  # TEST ROC curves; the positive class is label 1.
  fig, axes = plt.subplots(2,2,figsize=(10,7))
  for row,s in enumerate([-3,-10]):
      r = binary_results[s]
      for col,name in enumerate(["LDA","QDA"]):
          RocCurveDisplay.from_estimator(r["models"][name],
              r["X_test"],r["y_test"],ax=axes[row,col],name=name)
          axes[row,col].plot([0,1],[0,1],"k--",lw=.8)
          axes[row,col].set_title(f"{name} - SNR {s} dB")
  fig.tight_layout()
  plt.show()


RESULTS


 SNR                LDA AUC                 QDA AUC

  -3 dB                    0.957424                         0.957379

 -10 dB                   0.785035                         0.783575





Lab 1  | Study report                                                                                               9

## Page 10

FIGURES





    TEST ROC curves: −3 dB above and −10 dB below. The dashed diagonal represents random ranking.

EXPLANATION

A ROC curve plots the true-positive rate against the false-positive rate as the decision
threshold changes. The positive class is label 1:

                        TP              FP
             TPR =                           ​,   FPR =                           ​.
                     TP + FN          FP + TN

TPR is the fraction of actual positives detected; FPR is the fraction of actual negatives wrongly
predicted positive. The dashed diagonal is a random-ranking reference, with AUC = 0.5.

At −3 dB the AUC is about 0.957; at −10 dB it falls to about 0.784. The curves move towards
the diagonal as discrimination worsens. LDA and QDA remain very similar.

AUC is not accuracy: Q2 uses the default decision rule; AUC evaluates ranking across
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            ​. These are TEST curves, not the training curves shown earlier inthresholds. It is not 1 − Pe
Notebook 1.





Lab 1  | Study report                                                                                               10

## Page 11

Q5 Mahalanobis distance


NOTEBOOK REFERENCE
Notebook 1 · Part 1: Linear and quadratic discriminant classifiers on Gaussian data
3. Linear and Quadratic Discriminant Analysis → Mahalanobis distance (on the training set), original cell 32,
defines the function; Mahalanobis distance on test set, original cell 40, applies it to TEST. Also depends on
Test Set Generation, original cell 35.

Compute the Mahalanobis distance between the two classes on the TEST set for
SNR = 3, 0, −3 and −10 dB. Compare the results and explain why reversing the
parameter order changes them.

CODE


  # EXPLICIT CORRECTION: mean per feature, not the original scalar mean.
  # This is the AVERAGE of SQUARED directed distances.
  def mean_squared_mahalanobis(x,reference):
      z = x-reference.mean(axis=0)
      C = np.cov(reference.T,ddof=1)
      return np.einsum("ij,ij->i",z,np.linalg.solve(C,z.T).T).mean()

  distances = {}
  for s,r in binary_results.items():
      x0 = r["X_test"][r["y_test"]==0]
      x1 = r["X_test"][r["y_test"]==1]
      distances[s] = (mean_squared_mahalanobis(x0,x1),
                      mean_squared_mahalanobis(x1,x0))
      print(s,"dB | D2(0->1), D2(1->0):",distances[s])
  snrs = sorted(distances)
  fig,ax = plt.subplots(figsize=(6,4))
  for j,label in enumerate(["Class 0 to class 1","Class 1 to class 0"]):
      ax.plot(snrs,[distances[s][j] for s in snrs],"o-",label=label)
  ax.plot(snrs,[3+12*10**(s/10) for s in snrs],"k--",label="Population reference")
  ax.set(xlabel="SNR (dB)",ylabel="Mean squared distance",title="Mahalanobis comparison")
  ax.set_xticks(snrs)
  ax.grid(alpha=.25)
  ax.legend()
  fig.tight_layout()
  plt.show()


RESULTS


 SNR          D² 0 → 1            D² 1 → 0             Population reference

 3 dB          26.479284           26.823923           26.943148

 0 dB          14.805439           15.055336           15.000000

  -3 dB          8.933290            9.137836            9.014247

 -10 dB         4.171129            4.343121            4.200000





Lab 1  | Study report                                                                                               11

## Page 12

FIGURES





  ADDED STUDY PLOT. Average squared directed distances. The dashed line is the population-parameter
                                                  reference.

EXPLANATION

This follows the notebook's average of squared, directed Mahalanobis distances. The
displayed code explicitly corrects the original scalar np.mean(data) to a mean per feature,
mean(axis=0). It does not take a square root.

                               1





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                ​                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          ​                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        ​           D                            2 (A → B) =                                                                                                                             ​).                                                         ​(x − μB                                                                                                                ​) TCB−1 ​(x − μB                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            ​ ∑                          n A                                    x∈A

As in the original flow, reference parameters are estimated from TEST samples. This is
descriptive analysis, not part of model fitting. The lecture slides use a sum, whereas the
notebook uses its average; multiply by 1000 to recover that sum here.

Reversing the order changes the reference mean and covariance. The two estimated
covariances differ even though the population covariances are equal. A distance between two
centroids using one common covariance would be symmetric.

Distances decrease with SNR because the fixed mean separation represents fewer noise
                                                                                      dB ​/10units. With population parameters, the expected average is 3 + 12 ⋅10SNR        ; 3 comes
from within-class spread. The dashed curve is that population reference, not a fitted result.



Lab 1  | Study report                                                                                               12

## Page 13

Q6 QPSK with zero correlation


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
1. Data generation → Parameter initialization / Dataset generation / Scatter plot; 2. LDA and QDA Classifiers
→ Decision boundaries for the lineal model / Plotting decision regions. Original cells 7, 9–10, 12, 14, 16, 18,
20–21. Common covariance, ro = [0,0,0,0].

For SNR = 10 dB and ρ = 0, include the scatter plot, decision boundaries,
confusion matrices and error probabilities obtained by LC and QC. Compare their
metrics and discuss the results.

CODE


  # Notebook 2 flow: evaluation is on TRAIN, as in the supplied notebook.
  def run_qpsk(snr_db,ro,sigma0_factor=1):
      rng = np.random.default_rng(5)
      shuffle_rng = np.random.RandomState(5)
      means = .5*np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
      sigma = (.5/10**(snr_db/10))*np.ones(4)
      sigma[0] *= sigma0_factor  # BEFORE constructing covariance matrices.
      cov = np.array([sigma[k]/2*np.array([[1,ro[k]],[ro[k],1]])
                      for k in range(4)])
      X = np.vstack([rng.multivariate_normal(means[k],cov[k],1000)
                     for k in range(4)])
      y = np.repeat(np.arange(4),1000)
      order = shuffle_rng.permutation(len(X))
      X,y = X[order],y[order]
      models = {
          "LDA": LinearDiscriminantAnalysis(store_covariance=True),
          "QDA": QuadraticDiscriminantAnalysis(store_covariance=True)}
      r = {"X":X,"y":y,"sigma":sigma,"cov":cov,"ro":ro,
           "snr":snr_db,"models":models,"error":{},"cm":{}}
      for name,model in models.items():
          model.fit(X,y)
          predicted = model.predict(X)
          r["error"][name] = 1-accuracy_score(y,predicted)
          r["cm"][name] = confusion_matrix(y,predicted)
      return r


  # Plot actual predicted regions, with consistent class colours.
  def plot_qpsk(r,include_scatter=True):
      X,y = r["X"],r["y"]
      colours = ["tab:blue","tab:orange","tab:green","tab:red"]
      def samples(ax):
          for k,colour in enumerate(colours):
              ax.scatter(X[y==k,0],X[y==k,1],s=7,alpha=.4,
                         color=colour,label=f"Class {k+1}")
          ax.set(xlabel="Feature 1",ylabel="Feature 2")
          ax.legend(fontsize=8)
      if include_scatter:
          fig,ax = plt.subplots(figsize=(6,5))
          samples(ax)
          ax.set_title(f"QPSK data - nominal SNR {r['snr']} dB")
          fig.tight_layout()
          plt.show()



Lab 1  | Study report                                                                                               13

## Page 14

gx = np.linspace(X[:,0].min()-.5,X[:,0].max()+.5,300)
      gy = np.linspace(X[:,1].min()-.5,X[:,1].max()+.5,300)
      xx,yy = np.meshgrid(gx,gy)  # Only controls drawing resolution.
      fig,axes = plt.subplots(1,2,figsize=(10,4.5))
      for ax,(name,model) in zip(axes,r["models"].items()):
          Z = model.predict(np.c_[xx.ravel(),yy.ravel()]).reshape(xx.shape)
          ax.contourf(xx,yy,Z,levels=[-.5,.5,1.5,2.5,3.5],
                      cmap=ListedColormap(colours),alpha=.18)
          ax.contour(xx,yy,Z,levels=[.5,1.5,2.5],colors="black",linewidths=.6)
          samples(ax)
          ax.set_title(f"{name} - nominal SNR {r['snr']} dB")
      fig.tight_layout()
      plt.show()

  r0 = run_qpsk(10,[0,0,0,0])
  print("TRAIN errors:",r0["error"])
  for name,M in r0["cm"].items():
      print(name,M,sep="\n")
  plot_qpsk(r0)


RESULTS


 Case                       LDA error              QDA error

 TRAIN, 4000 samples                0.00225 (0.225%)              0.00200 (0.200%)


Rows: true class. Columns: predicted class.

LDA                           QDA

 True / pred.      1      2       3      4         True / pred.      1      2       3      4

 1              999    0       1      0        1              999    0       1      0

 2              0      1000    0      0        2              0      1000    0      0

 3              4      0       995    1        3              3      0       996    1

 4              0      2       1      997      4              0      2       1      997





Lab 1  | Study report                                                                                               14

## Page 15

FIGURES





         QPSK samples with rho = 0. Classes 1–4 in the figure correspond to code labels 0–3.





     LDA and QDA predicted regions for rho = 0. Points: true classes; background: predicted classes.



Lab 1  | Study report                                                                                               15

## Page 16

EXPLANATION

QPSK uses four means at the corners of a square and two features per sample. At SNR = 10
dB, mean energy is 0.5 and sigma[k] is 0.05. In Notebook 2 this variable represents total
noise variance σ2 , not a standard deviation. For ρ = 0 , C = 0.025I , so clusters are
approximately circular.

Following the supplied notebook, errors are measured on the same 4000 samples used for
TRAIN. LDA makes 9 errors and QDA 8. One sample does not establish QDA superiority:
population covariance is common, so MAP boundaries are linear.

Points show true classes; background colours show predicted classes. Black contours locate
changes of predicted region. The 300 × 300 mesh is only for drawing and does not change the
fitted models or error rates. The original g_i=0 lines are not generally multiclass boundaries;
those satisfy g_i=g_j where the tied classes beat the others.





Lab 1  | Study report                                                                                               16

## Page 17

Q7 QPSK with common correlation


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
Same subsections as Q6: 1. Data generation → Parameter initialization / Dataset generation / Scatter plot; 2.
LDA and QDA Classifiers → Plotting decision regions. Change ro in original cell 9 to [0.5,0.5,0.5,0.5], then
repeat the remaining steps.

Repeat the analysis of Q6 with SNR = 10 dB and ρ = 0.5 for every class. Compare
the two classifiers and discuss the results.

CODE


  # Same SNR, means and sample sizes as Q6; change only ro.
  r05 = run_qpsk(10,[.5,.5,.5,.5])
  print("TRAIN errors:",r05["error"])
  for name,M in r05["cm"].items():
      print(name,M,sep="\n")
  plot_qpsk(r05)


RESULTS


 Case                       LDA error              QDA error

 TRAIN, 4000 samples                0.00000 (0.000%)              0.00000 (0.000%)


Rows: true class. Columns: predicted class.

LDA                           QDA

 True / pred.     1       2       3       4          True / pred.     1       2       3       4

 1             1000    0       0       0         1             1000    0       0       0

 2             0       1000    0       0         2             0       1000    0       0

 3             0       0       1000    0         3             0       0       1000    0

 4             0       0       0       1000      4             0       0       0       1000





Lab 1  | Study report                                                                                               17

## Page 18

FIGURES





                       QPSK samples with common rho = 0.5.





   LDA and QDA predicted regions for common rho = 0.5. Both TRAIN error rates are zero in this sample.



Lab 1  | Study report                                                                                               18

## Page 19

EXPLANATION

The common covariance is

                                    0.025   0.0125




                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               ​                                                                                                                                                                                                                                                                                    ​                   C =                                                                                     ,                     ( 0.0125   0.025 )

with eigenvalues 0.0125 and 0.0375. Clusters stretch along (1, 1) and their semiaxis ratio is
   ​3. LDA can exploit this correlation through the common covariance in its decision rule.

Both models classify all 4000 TRAIN samples correctly in this realisation. Zero training error
does not imply zero population error, or guarantee error-free predictions on new samples.
The data-generating model still has a common covariance, so class-specific covariances are
not required.





Lab 1  | Study report                                                                                               19

## Page 20

Q8 Comparing the common covariances


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
Comparison across the two case 2 executions. Relates 1. Data generation → Parameter initialization / Scatter
plot to 2. LDA and QDA Classifiers → Plotting decision regions. Uses Q6 and Q7; it does not require a new
training run.

Compare and discuss the results of Q6 and Q7. The Word report says “Q8 and
Q9”; this circular reference is corrected according to the lab guide.

CODE


  # Reuse Q6 and Q7; no additional training is needed.
  for label,r in [("rho = 0",r0),("rho = 0.5",r05)]:
      print(label,"TRAIN errors:",r["error"])
      print("Trace:",np.trace(r["cov"][0]))
      print("Eigenvalues:",np.linalg.eigvalsh(r["cov"][0]))
  fig,ax = plt.subplots(figsize=(6,4))
  x = np.arange(2)
  for j,name in enumerate(["LDA","QDA"]):
      values = [100*r["error"][name] for r in [r0,r05]]
      bars = ax.bar(x+(j-.5)*.3,values,width=.3,label=name)
      ax.bar_label(bars,labels=[f"{v:.3f}%" for v in values],padding=3)
  ax.set(xticks=x,xticklabels=["rho = 0","rho = 0.5"],
         ylabel="TRAIN error (%)",title="Common covariance comparison",ylim=(0,.3))
  ax.legend()
  fig.tight_layout()
  plt.show()


RESULTS


 Case              Eigenvalues                  Trace       LDA / QDA error

 rho = 0             0.025 / 0.025                   0.05         0.225% / 0.200%

 rho = 0.5           0.0125 / 0.0375                 0.05       0% / 0%





Lab 1  | Study report                                                                                               20

## Page 21

FIGURES





 ADDED STUDY PLOT. Direct comparison of Q6 and Q7 TRAIN errors; the labels explicitly show the zero-error
                                                     bars.

EXPLANATION

Changing ρ from 0 to 0.5 keeps the covariance trace at 0.05. Noise is redistributed across
directions: eigenvalues change from (0.025, 0.025) to (0.0125, 0.0375). Circular clusters
become ellipses.

For this sample, both classifiers' errors fall to zero. Some separation directions become more
informative and LDA exploits them. This does not mean stronger correlation always reduces
error: the locations of the means relative to the ellipses also matter.

SNR, means, sample sizes and seeds are held fixed; only ro changes. The bar chart is a
comparison of the Q6 and Q7 TRAIN results, not another experiment. Q8's circular cross-
reference in the Word report is resolved using the guide.





Lab 1  | Study report                                                                                               21

## Page 22

Q9 Different class covariances


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
1. Data generation → Parameter initialization / Dataset generation; 2. LDA and QDA Classifiers, especially
original cell 16. Change SNR in cell 7 and ro in cell 9. Scatter plot / Plotting decision regions explain the
geometry, which is shown again in Q11.

For case 3, use ro = [0.5, 0, −0.5, 0.8]. Include the error probabilities obtained by
LC and QC for SNR = 5 and 10 dB. Compare their metrics and discuss the results.

CODE


  # Case 3: each class has a different correlation.
  case3_ro = [.5,0,-.5,.8]
  r5 = run_qpsk(5,case3_ro)
  r10 = run_qpsk(10,case3_ro)
  for r in [r5,r10]:
      print(r["snr"],"dB | TRAIN errors:",r["error"])
  fig,ax = plt.subplots(figsize=(6,4))
  for name in ["LDA","QDA"]:
      ax.plot([5,10],[100*r["error"][name] for r in [r5,r10]],"o-",label=name)
  ax.set(xticks=[5,10],xlabel="Nominal SNR (dB)",ylabel="TRAIN error (%)",
         title="Different class covariances")
  ax.grid(alpha=.25)
  ax.legend()
  fig.tight_layout()
  plt.show()


RESULTS


 Nominal SNR, TRAIN            LDA error              QDA error

 5 dB                               0.06275 (6.275%)              0.05900 (5.900%)

 10 dB                              0.00150 (0.150%)              0.00050 (0.050%)





Lab 1  | Study report                                                                                               22

## Page 23

FIGURES





         ADDED STUDY PLOT. Case 3 TRAIN error rates at the two requested SNR values.

EXPLANATION

Each class now has a different correlation and covariance. QDA matches this model; LDA
forces a common covariance even though cluster orientations differ.

At 5 dB, LDA makes 251 errors and QDA 236; at 10 dB they make 6 and 2. QDA improves the
observed error in both cases, and higher SNR strongly reduces overlap. The chart connects
only the two requested SNR values; intermediate values were not evaluated.

These are TRAIN results. An independent TEST set would be needed to quantify the
advantage on new data. See Q11 for the corresponding samples and decision regions.





Lab 1  | Study report                                                                                               23

## Page 24

Q10 Theoretical and sample eigenvalues


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
1. Data generation → Parameter initialization (theoretical covariances, original cell 10) / Dataset generation
(sample data, original cell 12). The scipy.linalg.eigvals analysis is an ADDITION required by the report, not a
pre-existing notebook subsection. Connects directly to Q1.

For one SNR value, complete the table with the theoretical eigenvalues from Q1
and the eigenvalues of the sample covariance matrices. Add code using
scipy.linalg.eigvals. Here we use SNR = 10 dB, case 3, before increasing any class
variance.

CODE


  # ADDED ANALYSIS explicitly requested in Q10: scipy.linalg.eigvals.
  # SNR = 10 dB, case 3, BEFORE scaling sigma[0] in Q12.
  eigenvalues = []
  for k in range(4):
      Xk = r10["X"][r10["y"]==k]
      sample_cov = np.cov(Xk.T,ddof=1)
      empirical = np.sort(eigvals(sample_cov).real)
      theoretical = np.sort(r10["sigma"][k]/2*np.array([
          1-r10["ro"][k],1+r10["ro"][k]]))
      eigenvalues.append((theoretical,empirical))
      print(f"Class {k+1}: theoretical={theoretical}; sample={empirical}")
  fig,axes = plt.subplots(2,1,figsize=(6,6))
  x = np.arange(4)
  for j,ax in enumerate(axes):
      ax.bar(x-.18,[t[j] for t,e in eigenvalues],.36,label="Theoretical")
      ax.bar(x+.18,[e[j] for t,e in eigenvalues],.36,label="Sample")
      ax.set(xticks=x,xticklabels=["1","2","3","4"],xlabel="Class",
             ylabel="Eigenvalue",title=["Smaller eigenvalue","Larger eigenvalue"][j])
      ax.legend()
  fig.tight_layout()
  plt.show()


RESULTS


 Class       rho       Theoretical eigenvalues              Sample eigenvalues

 1            0.5       0.012500 / 0.037500                     0.011768 / 0.036918

 2          0        0.025000 / 0.025000                     0.025492 / 0.026301

 3             -0.5      0.012500 / 0.037500                     0.012757 / 0.039013

 4            0.8       0.005000 / 0.045000                     0.005088 / 0.045993





Lab 1  | Study report                                                                                               24

## Page 25

FIGURES





 ADDED STUDY PLOT. Theoretical versus sample eigenvalues, separated into smaller and larger eigenvalue
                                                  panels.

EXPLANATION

                    2At SNR = 10 dB, σ = 0.5/10 = 0.05 . Apply Q1 separately to each class correlation and
compare against the sample covariance estimated with ddof=1.

Both eigenvalue pairs are sorted from smaller to larger. eigvals can return complex values in
general; these are real symmetric covariance matrices, so their eigenvalues are real and .real
is appropriate here.

The empirical values are close to, but not identical to, the theoretical values because each
covariance is estimated from 1000 samples. The two chart panels separate the smaller and
larger eigenvalues. This analysis uses the unscaled case 3 data, before Q12 multiplies
sigma[0]. It is the new code explicitly requested by the report.



Lab 1  | Study report                                                                                               25

## Page 26

Q11 Cluster shape and decision regions


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
1. Data generation → Scatter plot, original cell 14; 2. LDA and QDA Classifiers → Plotting decision regions,
original cells 20–21. Uses the case 3 runs from Q9 and eigenvalue interpretation from Q1 / Q10.

Include scatter plots for LC and QC using SNR = 5 and 10 dB. Relate the cluster
shapes to the eigenvalues of the covariance matrices.

CODE


  # Overlay the data and predicted regions for both SNR values.
  # Full plotting code is provided under Q6.
  plot_qpsk(r5,include_scatter=False)
  plot_qpsk(r10,include_scatter=False)


RESULTS

Case 3 uses the same data and fitted models as Q9. Both SNR values are shown below.

FIGURES





       Case 3 at 5 dB: LDA on the left, QDA on the right. Samples and predicted regions are overlaid.





Lab 1  | Study report                                                                                               26

## Page 27

Case 3 at 10 dB: LDA on the left, QDA on the right. Higher SNR makes the clusters smaller.

EXPLANATION

At 10 dB, class 2 is circular because its eigenvalues are equal. Classes 1 and 3 have
eigenvalues (0.0125, 0.0375), but opposite orientations because their correlations have
opposite signs. Class 4 has (0.005, 0.045), giving the most elongated cluster and a semiaxis
ratio of 3.





                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          ​At 5 dB, all eigenvalues are  10                ≈ 3.1623 times larger than at 10 dB, because noise
variance is inversely proportional to linear SNR. Semiaxes grow by the square root of that
factor, about 1.7783. Orientations remain unchanged, but larger clusters overlap more.

LDA gives straight boundaries; QDA can fit curved boundaries to different orientations and
spreads. Each panel overlays actual samples and predicted regions, directly connecting
cluster shape to classifier behaviour.





Lab 1  | Study report                                                                                               27

## Page 28

Q12 One class with much larger variance


NOTEBOOK REFERENCE
Notebook 2 · Part 2: Eigenvalues of the covariance matrix and cluster shape
1. Data generation → Parameter initialization (multiply sigma[0] before covariance construction in original cell
10) / Dataset generation / Scatter plot; 2. LDA and QDA Classifiers → Plotting decision regions. The ×30
modification comes from guide §4.2; reuse the case 3 parameters of Q9.

For nominal SNR = 10 dB and case 3, multiply sigma[0] by 30, as specified in the
guide. Include error probabilities, scatter plots and decision boundaries. Compare
the classifiers, justify the results and state the new sigma[0].

CODE


  # Multiply sigma[0] by 30 BEFORE constructing its covariance.
  r30 = run_qpsk(10,case3_ro,sigma0_factor=30)
  print("New sigma[0]:",r30["sigma"][0])
  print("New class 1 covariance:",r30["cov"][0],sep="\n")
  print("TRAIN errors:",r30["error"])
  for name,M in r30["cm"].items():
      print(name,M,sep="\n")
  plot_qpsk(r30)


RESULTS


 Case                      LDA error               QDA error

 TRAIN, 4000 samples               0.12700 (12.700%)              0.04875 (4.875%)


New sigma[0] = 1.5. Class 1 covariance: [[0.75, 0.375], [0.375, 0.75]].

Rows: true class. Columns: predicted class.

LDA                           QDA

 True / pred.       1      2      3      4          True / pred.       1      2      3      4

 1              505    174    192    129      1              841    55     62     42

 2              1      997    0      2        2              14     986    0      0

 3              3      0      991    6        3              12     0      988    0

 4              1      0      0      999      4              10     0      0      990





Lab 1  | Study report                                                                                               28

## Page 29

FIGURES





                QPSK samples after multiplying the class 1 covariance by 30.





             Predicted regions after increasing class 1 variance: LDA on the left, QDA on the right.



Lab 1  | Study report                                                                                               29

## Page 30

EXPLANATION

The new sigma[0] is 1.5, instead of 0.05. The class 1 covariance is

                                      0.75   0.375




                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        ​                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           ​                                                                                                                                                                                                                                               ​                   =                                                                                    ,                   C 1                      ( 0.375   0.75 )

with eigenvalues 0.375 and 1.125. The whole covariance is multiplied by 30 while preserving
its correlation; the other three covariances are unchanged.

LDA makes 508 errors (12.70%) and QDA 195 (4.875%), an observed reduction of 7.825
percentage points. LDA correctly classifies 505/1000 class 1 samples; QDA classifies
841/1000. A pooled covariance mixes the large class 1 spread with the small spreads of the
other classes. QDA models both scales separately.

The 10 dB value is nominal, before enlarging that class. Its effective SNR becomes
10 −10 log 10 ​(30) ≈ −4.77 dB; the others keep their original SNR. All errors here are
measured on TRAIN.





Lab 1  | Study report                                                                                               30
