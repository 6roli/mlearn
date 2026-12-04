import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigvals
from sklearn.discriminant_analysis import (
    LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis)
from sklearn.metrics import (
    accuracy_score, confusion_matrix, roc_auc_score, RocCurveDisplay)
from matplotlib.colors import ListedColormap

# Q1 Autovalores de una covarianza
# Q1 es teórica: este código verifica un ejemplo numérico.
sigma2, rho = 0.05, 0.5
C = sigma2/2 * np.array([[1, rho], [rho, 1]])
teoricos = np.sort(sigma2/2 * np.array([1-rho, 1+rho]))
print("Autovalores por fórmula:", teoricos)
print("Autovalores de la matriz:", np.linalg.eigvalsh(C))

# Q2 Error al variar la SNR
# Flujo de la parte 1, reorganizado para repetir cada SNR.
def ejecutar_binario(snr_db):
    rng = np.random.default_rng(5)
    orden_rng = np.random.RandomState(5)
    medias = 0.5*np.array([[1,1,1], [-1,-1,-1]])/np.sqrt(3)
    C = (0.25 / 10**(snr_db/10) / 3) * np.eye(3)
    y = np.repeat([0, 1], 1000)
    def generar():
        X = np.vstack([rng.multivariate_normal(m, C, 1000)
                       for m in medias])
        orden = orden_rng.permutation(len(X))
        return X[orden], y[orden]
    Xtr, ytr = generar()
    Xte, yte = generar()  # Nuevas muestras, no reutiliza TRAIN.
    modelos = {
        "LDA": LinearDiscriminantAnalysis(store_covariance=True),
        "QDA": QuadraticDiscriminantAnalysis(store_covariance=True)}
    r = {"Xte": Xte, "yte": yte, "error": {}, "cm": {},
         "auc": {}, "modelos": modelos}
    for nombre, modelo in modelos.items():
        modelo.fit(Xtr, ytr)
        pred = modelo.predict(Xte)
        r["error"][nombre] = 1-accuracy_score(yte, pred)
        r["cm"][nombre] = confusion_matrix(yte, pred)
        r["auc"][nombre] = roc_auc_score(
            yte, modelo.decision_function(Xte))
    return r

resultados_bin = {s: ejecutar_binario(s) for s in [3, 0, -3, -10]}
for s, r in resultados_bin.items():
    print(s, "dB | errores TEST LDA/QDA:", r["error"])

# Q3 Matrices de confusión
# Reutiliza las ejecuciones de Q2; no vuelve a entrenar.
for s in [-3, -10]:
    for nombre in ["LDA", "QDA"]:
        print(f"SNR {s} dB - {nombre} - TEST")
        print(resultados_bin[s]["cm"][nombre])

# Q4 Curvas ROC
# ROC sobre TEST; la clase positiva es la etiqueta 1.
fig, axes = plt.subplots(2, 2, figsize=(10, 7))
for fila, s in enumerate([-3, -10]):
    r = resultados_bin[s]
    for col, nombre in enumerate(["LDA", "QDA"]):
        RocCurveDisplay.from_estimator(
            r["modelos"][nombre], r["Xte"], r["yte"],
            ax=axes[fila, col], name=nombre)
        axes[fila, col].plot([0,1], [0,1], "k--", lw=0.8)
        axes[fila, col].set_title(f"{nombre} - SNR {s} dB")
fig.tight_layout()
plt.show()

# Q5 Distancia de Mahalanobis
# CORRECCIÓN EXPLÍCITA del original: media por variable.
# Devuelve el PROMEDIO de las distancias CUADRADAS.
def mahalanobis_media_cuadrada(x, referencia):
    mu = referencia.mean(axis=0)  # Original: np.mean(data).
    C = np.cov(referencia.T, ddof=1)
    z = x-mu
    # solve evita la inversa explícita y una matriz de tamaño N x N.
    return np.einsum("ij,ij->i", z, np.linalg.solve(C, z.T).T).mean()

distancias = {}
for s, r in resultados_bin.items():
    x0 = r["Xte"][r["yte"] == 0]
    x1 = r["Xte"][r["yte"] == 1]
    d01 = mahalanobis_media_cuadrada(x0, x1)
    d10 = mahalanobis_media_cuadrada(x1, x0)
    distancias[s] = (d01, d10)
    print(f"{s} dB: D2(0->1)={d01:.6f}; D2(1->0)={d10:.6f}")

# Q6 QPSK con correlación cero
# Flujo de la parte 2. Evalúa sobre TRAIN, como el original.
def ejecutar_qpsk(snr_db, ro, factor_sigma0=1):
    rng = np.random.default_rng(5)
    orden_rng = np.random.RandomState(5)
    medias = 0.5*np.array([[1,1], [1,-1], [-1,1], [-1,-1]])
    sigma = (0.5 / 10**(snr_db/10)) * np.ones(4)
    sigma[0] *= factor_sigma0  # ANTES de construir C: necesario en Q12.
    cov = np.array([sigma[k]/2 * np.array([[1,ro[k]], [ro[k],1]])
                    for k in range(4)])
    X = np.vstack([rng.multivariate_normal(medias[k], cov[k], 1000)
                   for k in range(4)])
    y = np.repeat(np.arange(4), 1000)
    orden = orden_rng.permutation(len(X))
    X, y = X[orden], y[orden]
    modelos = {
        "LDA": LinearDiscriminantAnalysis(store_covariance=True),
        "QDA": QuadraticDiscriminantAnalysis(store_covariance=True)}
    r = {"X": X, "y": y, "sigma": sigma, "cov": cov, "ro": ro,
         "snr": snr_db, "modelos": modelos, "error": {}, "cm": {}}
    for nombre, modelo in modelos.items():
        modelo.fit(X, y)
        pred = modelo.predict(X)
        r["error"][nombre] = 1-accuracy_score(y, pred)
        r["cm"][nombre] = confusion_matrix(y, pred)
    return r

# Presentación de los datos y las regiones que realmente se predicen.
def dibujar_qpsk(r, incluir_scatter=True):
    X, y = r["X"], r["y"]
    colores = ["tab:blue", "tab:orange", "tab:green", "tab:red"]
    def muestras(ax):
        for k, color in enumerate(colores):
            ax.scatter(X[y==k,0], X[y==k,1], s=7, alpha=0.4,
                       color=color, label=f"Clase {k+1}")
        ax.set(xlabel="Variable 1", ylabel="Variable 2")
        ax.legend(fontsize=8)
    if incluir_scatter:
        fig, ax = plt.subplots(figsize=(6, 5))
        muestras(ax)
        ax.set_title(f"QPSK - SNR nominal {r['snr']} dB")
        fig.tight_layout()
        plt.show()
    gx = np.linspace(X[:,0].min()-0.5, X[:,0].max()+0.5, 300)
    gy = np.linspace(X[:,1].min()-0.5, X[:,1].max()+0.5, 300)
    xx, yy = np.meshgrid(gx, gy)  # Malla solo para visualizar.
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
    for ax, (nombre, modelo) in zip(axes, r["modelos"].items()):
        Z = modelo.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
        ax.contourf(xx, yy, Z, levels=[-.5,.5,1.5,2.5,3.5],
                    cmap=ListedColormap(colores), alpha=0.18)
        ax.contour(xx, yy, Z, levels=[.5,1.5,2.5], colors="black", linewidths=.6)
        muestras(ax)
        ax.set_title(f"{nombre} - SNR nominal {r['snr']} dB")
    fig.tight_layout()
    plt.show()

r0 = ejecutar_qpsk(10, [0,0,0,0])
print("Errores TRAIN:", r0["error"])
for nombre, matriz in r0["cm"].items():
    print(nombre, matriz, sep="\n")
dibujar_qpsk(r0)

# Q7 QPSK con correlación común
# Misma SNR y tamaños de muestra que Q6; solo cambia ro.
r05 = ejecutar_qpsk(10, [0.5,0.5,0.5,0.5])
print("Errores TRAIN:", r05["error"])
for nombre, matriz in r05["cm"].items():
    print(nombre, matriz, sep="\n")
dibujar_qpsk(r05)

# Q8 Comparar las dos covarianzas comunes
# Comparación de Q6 y Q7: no son nuevas ejecuciones.
for etiqueta, r in [("rho=0", r0), ("rho=0.5", r05)]:
    print(etiqueta, "errores TRAIN:", r["error"])
    print("Traza:", np.trace(r["cov"][0]))
    print("Autovalores:", np.linalg.eigvalsh(r["cov"][0]))

# Q9 Covarianzas distintas por clase
# Caso 3: cada clase tiene una correlación diferente.
ro_caso3 = [0.5, 0, -0.5, 0.8]
r5 = ejecutar_qpsk(5, ro_caso3)
r10 = ejecutar_qpsk(10, ro_caso3)
for r in [r5, r10]:
    print(r["snr"], "dB | errores TRAIN:", r["error"])

# Q10 Autovalores teóricos y muestrales
# AÑADIDO SOLICITADO EN Q10: scipy.linalg.eigvals.
# Se elige SNR = 10 dB del caso 3, sin multiplicar sigma.
autovalores = []
for k in range(4):
    Xk = r10["X"][r10["y"] == k]
    Ck = np.cov(Xk.T, ddof=1)
    empiricos = np.sort(eigvals(Ck).real)
    teoricos = np.sort(r10["sigma"][k]/2 * np.array([
        1-r10["ro"][k], 1+r10["ro"][k]]))
    autovalores.append((teoricos, empiricos))
    print(f"Clase {k+1}: teóricos={teoricos}; empíricos={empiricos}")

# Q11 Forma de las nubes y regiones de decisión
# Cada gráfico superpone las muestras y las regiones predichas.
# La función de dibujo está íntegra en Q6.
dibujar_qpsk(r5, incluir_scatter=False)
dibujar_qpsk(r10, incluir_scatter=False)

# Q12 Una clase con mucha más dispersión
# sigma[0] se multiplica por 30 ANTES de construir la covarianza.
r30 = ejecutar_qpsk(10, ro_caso3, factor_sigma0=30)
print("Nuevo sigma[0]:", r30["sigma"][0])
print("Nueva covarianza clase 1:", r30["cov"][0], sep="\n")
print("Errores TRAIN:", r30["error"])
for nombre, matriz in r30["cm"].items():
    print(nombre, matriz, sep="\n")
dibujar_qpsk(r30)