import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigvals
from sklearn.discriminant_analysis import (
    LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis)
from sklearn.metrics import (
    accuracy_score, confusion_matrix, roc_auc_score, RocCurveDisplay)
from matplotlib.colors import ListedColormap

# Q1 Covariance eigenvalues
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

# Q2 Error versus SNR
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

# Q3 Confusion matrices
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

# Q4 ROC curves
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

# Q5 Mahalanobis distance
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

# Q6 QPSK with zero correlation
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

# Q7 QPSK with common correlation
# Same SNR, means and sample sizes as Q6; change only ro.
r05 = run_qpsk(10,[.5,.5,.5,.5])
print("TRAIN errors:",r05["error"])
for name,M in r05["cm"].items():
    print(name,M,sep="\n")
plot_qpsk(r05)

# Q8 Comparing the common covariances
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

# Q9 Different class covariances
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

# Q10 Theoretical and sample eigenvalues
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

# Q11 Cluster shape and decision regions
# Overlay the data and predicted regions for both SNR values.
# Full plotting code is provided under Q6.
plot_qpsk(r5,include_scatter=False)
plot_qpsk(r10,include_scatter=False)

# Q12 One class with much larger variance
# Multiply sigma[0] by 30 BEFORE constructing its covariance.
r30 = run_qpsk(10,case3_ro,sigma0_factor=30)
print("New sigma[0]:",r30["sigma"][0])
print("New class 1 covariance:",r30["cov"][0],sep="\n")
print("TRAIN errors:",r30["error"])
for name,M in r30["cm"].items():
    print(name,M,sep="\n")
plot_qpsk(r30)