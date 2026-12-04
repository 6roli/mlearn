import os,sys,io,json,html,re,contextlib,base64,tempfile,subprocess
from pathlib import Path
W=Path(__file__).resolve().parent
O=W.parent
T=W/'report_unico';T.mkdir(exist_ok=True)
sys.path.insert(0,str(W/'packages'))
os.environ['MPLCONFIGDIR']=str(W/'mplconfig')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter
from pdf_estudio import markdown,K

SETUP='''import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigvals
from sklearn.discriminant_analysis import (
    LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis)
from sklearn.metrics import (
    accuracy_score, confusion_matrix, roc_auc_score, RocCurveDisplay)
from matplotlib.colors import ListedColormap'''

BLOCKS={
1:['''# Q1 es teórica: este código verifica un ejemplo numérico.
sigma2, rho = 0.05, 0.5
C = sigma2/2 * np.array([[1, rho], [rho, 1]])
teoricos = np.sort(sigma2/2 * np.array([1-rho, 1+rho]))
print("Autovalores por fórmula:", teoricos)
print("Autovalores de la matriz:", np.linalg.eigvalsh(C))'''],
2:['''# Flujo de la parte 1, reorganizado para repetir cada SNR.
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
    print(s, "dB | errores TEST LDA/QDA:", r["error"])'''],
3:['''# Reutiliza las ejecuciones de Q2; no vuelve a entrenar.
for s in [-3, -10]:
    for nombre in ["LDA", "QDA"]:
        print(f"SNR {s} dB - {nombre} - TEST")
        print(resultados_bin[s]["cm"][nombre])'''],
4:['''# ROC sobre TEST; la clase positiva es la etiqueta 1.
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
plt.show()'''],
5:['''# CORRECCIÓN EXPLÍCITA del original: media por variable.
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
    print(f"{s} dB: D2(0->1)={d01:.6f}; D2(1->0)={d10:.6f}")'''],
6:['''# Flujo de la parte 2. Evalúa sobre TRAIN, como el original.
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
    return r''',
'''# Presentación de los datos y las regiones que realmente se predicen.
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
    print(nombre, matriz, sep="\\n")
dibujar_qpsk(r0)'''],
7:['''# Misma SNR y tamaños de muestra que Q6; solo cambia ro.
r05 = ejecutar_qpsk(10, [0.5,0.5,0.5,0.5])
print("Errores TRAIN:", r05["error"])
for nombre, matriz in r05["cm"].items():
    print(nombre, matriz, sep="\\n")
dibujar_qpsk(r05)'''],
8:['''# Comparación de Q6 y Q7: no son nuevas ejecuciones.
for etiqueta, r in [("rho=0", r0), ("rho=0.5", r05)]:
    print(etiqueta, "errores TRAIN:", r["error"])
    print("Traza:", np.trace(r["cov"][0]))
    print("Autovalores:", np.linalg.eigvalsh(r["cov"][0]))'''],
9:['''# Caso 3: cada clase tiene una correlación diferente.
ro_caso3 = [0.5, 0, -0.5, 0.8]
r5 = ejecutar_qpsk(5, ro_caso3)
r10 = ejecutar_qpsk(10, ro_caso3)
for r in [r5, r10]:
    print(r["snr"], "dB | errores TRAIN:", r["error"])'''],
10:['''# AÑADIDO SOLICITADO EN Q10: scipy.linalg.eigvals.
# Se elige SNR = 10 dB del caso 3, sin multiplicar sigma.
autovalores = []
for k in range(4):
    Xk = r10["X"][r10["y"] == k]
    Ck = np.cov(Xk.T, ddof=1)
    empiricos = np.sort(eigvals(Ck).real)
    teoricos = np.sort(r10["sigma"][k]/2 * np.array([
        1-r10["ro"][k], 1+r10["ro"][k]]))
    autovalores.append((teoricos, empiricos))
    print(f"Clase {k+1}: teóricos={teoricos}; empíricos={empiricos}")'''],
11:['''# Cada gráfico superpone las muestras y las regiones predichas.
# La función de dibujo está íntegra en Q6.
dibujar_qpsk(r5, incluir_scatter=False)
dibujar_qpsk(r10, incluir_scatter=False)'''],
12:['''# sigma[0] se multiplica por 30 ANTES de construir la covarianza.
r30 = ejecutar_qpsk(10, ro_caso3, factor_sigma0=30)
print("Nuevo sigma[0]:", r30["sigma"][0])
print("Nueva covarianza clase 1:", r30["cov"][0], sep="\\n")
print("Errores TRAIN:", r30["error"])
for nombre, matriz in r30["cm"].items():
    print(nombre, matriz, sep="\\n")
dibujar_qpsk(r30)''']}

TITLES={1:'Autovalores de una covarianza',2:'Error al variar la SNR',3:'Matrices de confusión',4:'Curvas ROC',5:'Distancia de Mahalanobis',6:'QPSK con correlación cero',7:'QPSK con correlación común',8:'Comparar las dos covarianzas comunes',9:'Covarianzas distintas por clase',10:'Autovalores teóricos y muestrales',11:'Forma de las nubes y regiones de decisión',12:'Una clase con mucha más dispersión'}
QUESTIONS={
1:r'Deriva los autovalores de $C=\frac{\sigma^2}{2}\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$ en función de $\rho$ y $\sigma^2$.',
2:'Crea una tabla con las probabilidades de error de LC y QC sobre TEST para SNR de 3, 0, −3 y −10 dB. Compara y comenta los resultados.',
3:'Incluye las matrices de confusión de los dos clasificadores sobre TEST para SNR = −3 y −10 dB. Comenta los resultados.',
4:'Incluye las curvas ROC de ambos clasificadores sobre TEST para SNR = −3 y −10 dB. Comenta los resultados.',
5:'Calcula la distancia de Mahalanobis entre las dos clases sobre TEST para SNR de 3, 0, −3 y −10 dB. Compara los valores y explica por qué cambia el resultado al invertir el orden.',
6:'Con SNR = 10 dB y ρ = 0, incluye el scatter plot, las fronteras de decisión, las matrices de confusión y las probabilidades de error de LC y QC. Compara y justifica los resultados.',
7:'Repite el análisis de Q6 usando SNR = 10 dB y ρ = 0,5 en todas las clases. Compara los dos clasificadores.',
8:'Compara los resultados de Q6 y Q7. El Word remite a «Q8 y Q9»; se corrige esa referencia circular siguiendo la guía de la práctica.',
9:'Para el caso 3, con ro = [0,5; 0; −0,5; 0,8], incluye las probabilidades de error de LC y QC con SNR = 5 y 10 dB. Compara y comenta los resultados.',
10:'Para una SNR, completa la tabla con los autovalores teóricos de Q1 y los calculados a partir de las covarianzas muestrales. Añade código con scipy.linalg.eigvals. Aquí se elige 10 dB, caso 3 sin ampliar ninguna clase.',
11:'Incluye los scatter plots de LC y QC con SNR = 5 y 10 dB. Relaciona la forma de las nubes con los autovalores de las covarianzas.',
12:'Con SNR nominal = 10 dB y el caso 3, multiplica sigma[0] por 30. Incluye errores, scatter plots y fronteras; compara los clasificadores, justifica sus resultados e indica el nuevo sigma[0]. Este cambio de parámetros lo especifica la guía.'}

EXPLANATIONS={
1:r'''Para una gaussiana, la media sitúa el centro y la covarianza fija su dispersión y orientación. Los autovalores son las varianzas en las direcciones principales. La ecuación característica es

$$\det(C-\lambda I)=\left(\frac{\sigma^2}{2}-\lambda\right)^2-\left(\frac{\sigma^2\rho}{2}\right)^2=0.$$

Por tanto,

$$\lambda_+=\frac{\sigma^2}{2}(1+\rho),\qquad \lambda_-=\frac{\sigma^2}{2}(1-\rho).$$

Sus autovectores son $(1,1)/\sqrt{2}$ y $(1,-1)/\sqrt{2}$. Si $\rho=0$, los autovalores coinciden y la nube es circular. Si $\rho>0$, el eje mayor apunta en la dirección $(1,1)$; si $\rho<0$, en $(1,-1)$. La covarianza es definida positiva para $\sigma^2>0$ y $|\rho|<1$.

**Qué debes recordar:** la longitud de un semieje es proporcional a $\sqrt{\lambda}$, no a $\lambda$. El código solo verifica un ejemplo: la respuesta de Q1 es la derivación.''',
2:r'''Cada clase tiene 1000 muestras de TRAIN y otras 1000 muestras nuevas de TEST. Las medias están a distancia 1 y se mantienen fijas. La conversión es $\mathrm{SNR}_{lin}=10^{\mathrm{SNR}_{dB}/10}$. Al bajar la SNR aumenta la varianza del ruido, las nubes se solapan más y el error sube: aproximadamente del 1 % al 29 %.

Las dos clases comparten una covarianza isotrópica; por tanto, el clasificador MAP poblacional tiene frontera lineal. LDA representa esa hipótesis. QDA estima dos covarianzas distintas y no aporta una ventaja sistemática en este caso. La pequeña diferencia entre sus errores procede de la estimación con muestras finitas; una sola semilla no permite afirmar superioridad estadística.

**Por qué cambian las fronteras.** El discriminante gaussiano, omitiendo constantes comunes, es

$$g_k(x)=-\frac12\log|C_k|-\frac12(x-\mu_k)^TC_k^{-1}(x-\mu_k)+\log P(k).$$

Si todas las covarianzas son iguales, los términos cuadráticos en $x$ se cancelan al comparar dos clases y la frontera es lineal. Si las covarianzas son distintas, en general no se cancelan y la frontera puede ser cuadrática.

**Cómo leer el código:** primero se generan TRAIN y TEST por separado; después `fit` usa solo TRAIN y `predict` solo TEST. La semilla se reinicia en cada SNR para comparar realizaciones reproducibles.''',
3:r'''Filas: clase real; columnas: clase predicha. Cada fila suma 1000. La diagonal contiene aciertos y el resto, errores. A −3 dB ambos modelos cometen 222 errores de 2000; a −10 dB LDA comete 578 y QDA 585. Al bajar la SNR, el mayor solapamiento aumenta los errores de ambas clases.

El error de Q2 se recupera directamente de estas matrices:

$$\widehat P_e=1-\frac{\operatorname{tr}(M)}{\sum_{i,j}M_{ij}}.$$

Con la clase 1 como positiva: TN = $M_{00}$, FP = $M_{01}$, FN = $M_{10}$ y TP = $M_{11}$. TP y TN son aciertos; FP y FN son errores. Las dos clases presentan tasas de error similares.''',
4:r'''La ROC muestra la tasa de verdaderos positivos (TPR) frente a la tasa de falsos positivos (FPR). La clase positiva es la etiqueta 1:

$$\mathrm{TPR}=\frac{TP}{TP+FN},\qquad \mathrm{FPR}=\frac{FP}{FP+TN}.$$

TPR es la fracción de positivos reales detectados; FPR, la de negativos reales confundidos con positivos. Cada punto corresponde a un umbral distinto. La diagonal discontinua representa una ordenación aleatoria, con AUC = 0,5.

A −3 dB el AUC ronda 0,957; a −10 dB baja a aproximadamente 0,784. Las curvas se acercan a la diagonal: la discriminación empeora. LDA y QDA siguen siendo muy similares.

**AUC no es exactitud:** Q2 usa la decisión por defecto; el AUC resume la ordenación de las puntuaciones a través de todos los umbrales. No es igual a $1-\widehat P_e$.''',
5:r'''Se conserva la cantidad que promedia el notebook: distancias de Mahalanobis **cuadradas y dirigidas**. El código mostrado corrige `np.mean(data)` por una media por variable, `mean(axis=0)`. No toma raíz cuadrada.

$$D^2(A\to B)=\frac{1}{n_A}\sum_{x\in A}(x-\widehat\mu_B)^T\widehat C_B^{-1}(x-\widehat\mu_B).$$

Como en el flujo original, los parámetros de referencia se estiman sobre las muestras de TEST; es un análisis descriptivo y no interviene en el entrenamiento de LDA o QDA. Las diapositivas escriben una suma; el notebook calcula un promedio. Para obtener la suma de este experimento hay que multiplicar por 1000.

El orden cambia porque $A\to B$ usa la media y covarianza de B, mientras $B\to A$ usa las de A. Aunque las covarianzas poblacionales son iguales, sus estimaciones muestrales no coinciden exactamente. **Una distancia entre dos centroides calculada con una covarianza común sí sería simétrica.**

Los valores bajan al disminuir la SNR: la separación entre medias representa menos unidades de ruido. Con parámetros poblacionales, el promedio esperado es $3+12\cdot10^{\mathrm{SNR}_{dB}/10}$; el término 3 corresponde a la dispersión interna de una clase.''',
6:r'''QPSK usa cuatro medias en las esquinas de un cuadrado y dos variables por muestra. Para SNR = 10 dB, la energía media es 0,5 y `sigma[k]` vale 0,05. En la parte 2, esa variable representa la varianza total $\sigma^2$, no una desviación típica. Con $\rho=0$, $C=0,025I$ y las nubes son aproximadamente circulares.

Los errores se calculan sobre las mismas 4000 muestras usadas para entrenar, siguiendo el notebook suministrado. LDA comete 9 errores y QDA 8. La diferencia de una muestra no demuestra que QDA sea mejor: la covarianza poblacional es común y las fronteras MAP son lineales.

Los colores de fondo indican la clase predicha por el modelo; los puntos indican la clase real. Las líneas negras delimitan cambios de región. La malla de 300 × 300 solo sirve para dibujar; no cambia el entrenamiento ni el error. Las rectas `g_i=0` del original no son, en general, las fronteras multiclase; estas satisfacen `g_i=g_j` donde ambas clases son las ganadoras.''',
7:r'''La covarianza común es

$$C=\begin{pmatrix}0,025&0,0125\\0,0125&0,025\end{pmatrix},$$

con autovalores 0,0125 y 0,0375. Las nubes se alargan en la dirección $(1,1)$ y la razón de sus semiejes es $\sqrt{3}$. LDA puede aprovechar esa correlación porque utiliza la covarianza común en su regla de decisión.

En esta realización ambos modelos clasifican bien las 4000 muestras de TRAIN. **Error de entrenamiento cero no implica error poblacional cero**, ni garantiza que no habrá errores con muestras nuevas. QDA sigue sin necesitar una covarianza diferente por clase en el modelo generador.''',
8:r'''Al pasar de $\rho=0$ a $\rho=0,5$ no aumenta la traza de la covarianza: sigue valiendo 0,05. El ruido se redistribuye entre direcciones: los autovalores pasan de (0,025; 0,025) a (0,0125; 0,0375). Las nubes circulares se convierten en elipses.

En esta muestra el error baja a cero para ambos clasificadores. La correlación hace que algunas direcciones de separación sean más informativas y LDA las aprovecha mediante su covarianza común. No significa que aumentar la correlación reduzca siempre el error: también importa la posición de las medias respecto de las elipses.

**Control del experimento:** se conserva SNR = 10 dB, número de muestras, medias y semillas; solo cambia `ro`. Así puedes relacionar el cambio de resultados con la geometría.''',
9:r'''Ahora cada clase tiene su propia correlación y, por tanto, su propia covarianza. QDA representa esa hipótesis; LDA fuerza una covarianza común, aunque las orientaciones de las nubes sean distintas.

A 5 dB LDA comete 251 errores y QDA 236; a 10 dB cometen 6 y 2. QDA mejora el error observado en ambos casos, y el aumento de SNR reduce mucho el solapamiento. La flexibilidad adicional resulta adecuada al generador de datos de este apartado.

Las cifras son de **TRAIN**, como en Q6 y Q7. Para cuantificar la ventaja en datos nuevos haría falta un conjunto de TEST independiente; estas ejecuciones no lo evalúan.''',
10:r'''Para SNR = 10 dB, $\sigma^2=0,5/10=0,05$. Se aplica la expresión de Q1 a la correlación de cada clase y se compara con los autovalores de su covarianza muestral, estimada con `ddof=1`.

Se ordenan los dos autovalores de menor a mayor para comparar los pares. `eigvals` devuelve un tipo complejo en general; aquí las matrices son covarianzas reales simétricas y sus autovalores son reales, por eso se usa `.real`.

Los valores empíricos están próximos a los teóricos, pero no son idénticos porque se estiman con 1000 muestras por clase. El cálculo se hace **antes** de multiplicar `sigma[0]` en Q12. Este es el bloque de programación nuevo que pide expresamente el report.''',
11:r'''A 10 dB, la clase 2 es circular porque sus autovalores son iguales. Las clases 1 y 3 tienen autovalores (0,0125; 0,0375): ambas son elípticas, pero con orientaciones opuestas por el signo de $\rho$. La clase 4, con (0,005; 0,045), es la más alargada; su razón de semiejes es 3.

A 5 dB todos los autovalores son $\sqrt{10}\approx3,1623$ veces mayores que a 10 dB, porque el ruido es inversamente proporcional a la SNR lineal. Los semiejes aumentan por la raíz de ese factor, aproximadamente 1,7783. Las orientaciones permanecen iguales y el mayor tamaño aumenta el solapamiento.

LDA produce regiones separadas por rectas. QDA puede crear fronteras curvas para ajustar las distintas orientaciones y dispersión. Los gráficos superponen los puntos reales y las regiones predichas, por lo que cumplen el análisis de scatter y clasificación solicitado.''',
12:r'''El nuevo `sigma[0]` es 1,5, frente al valor anterior 0,05. La covarianza de la clase 1 es

$$C_1=\begin{pmatrix}0,75&0,375\\0,375&0,75\end{pmatrix},$$

con autovalores 0,375 y 1,125. Se ha multiplicado toda la matriz por 30, conservando la correlación. Las otras tres covarianzas no cambian.

LDA comete 508 errores (12,70 %) y QDA 195 (4,875 %). La reducción observada es de **7,825 puntos porcentuales**. En clase 1, LDA acierta 505/1000 muestras y QDA 841/1000. LDA mezcla la gran dispersión de esta clase con las covarianzas pequeñas al estimar una matriz común. QDA mantiene una covarianza por clase y se adapta mejor a las dos escalas.

Los 10 dB son la SNR nominal **antes** de ampliar esa clase. Su SNR efectiva pasa a $10-10\log_{10}(30)\approx-4,77$ dB. Las demás clases conservan su SNR. Todos los errores mostrados aquí son de entrenamiento.'''}

def execute():
    ns={}
    exec(SETUP,ns)
    ns['plt'].rcParams.update({'font.size':11,'axes.titlesize':12,'figure.dpi':110})
    captures={}
    for q,blocks in BLOCKS.items():
        figs=[]
        def show(*args,**kwargs):
            for num in plt.get_fignums():
                fig=plt.figure(num)
                name=T/f'q{q}_fig{len(figs)+1}.png'
                fig.savefig(name,dpi=170,bbox_inches='tight',facecolor='white')
                figs.append(name)
                plt.close(fig)
        plt.show=show
        log=io.StringIO()
        with contextlib.redirect_stdout(log):
            for block in blocks: exec(compile(block,f'<report Q{q}>','exec'),ns)
        captures[q]={'stdout':log.getvalue(),'figures':figs}
        (T/f'q{q}_ejecucion.txt').write_text(log.getvalue(),encoding='utf-8')
        print('Ejecutado Q'+str(q),flush=True)
    # Comprobar las métricas contra las ejecuciones previas verificadas.
    for s,r in ns['resultados_bin'].items():
        old=json.loads((W/'resultados'/f'p1_snr_{s}.json').read_text())
        for model in ['LDA','QDA']:
            assert abs(r['error'][model]-old[model.lower()+'_error'])<1e-12
            assert r['cm'][model].tolist()==old[model.lower()+'_cm']
    for name,tag in [('r0','rho0'),('r05','rho05'),('r5','caso3_5'),('r10','caso3_10'),('r30','sigma30')]:
        old=json.loads((W/'resultados'/f'p2_{tag}.json').read_text())
        for model in ['LDA','QDA']:
            assert abs(ns[name]['error'][model]-old[model.lower()+'_error'])<1e-12
            assert ns[name]['cm'][model].tolist()==old[model.lower()+'_cm']
    return ns,captures

def table(head,rows,cls=''):
    return '<table class="'+cls+'"><thead><tr>'+''.join('<th>'+html.escape(str(v))+'</th>' for v in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table>'
def matrices(r,offset=1):
    ret='<p class="caption">Filas: clase real. Columnas: clase predicha.</p><div class="matrix-pair">'
    for model in ['LDA','QDA']:
        M=r['cm'][model];n=len(M)
        ret+='<div><h4>'+model+'</h4>'+table(['Real / pred.']+[str(i+offset) for i in range(n)],[[str(i+offset)]+list(row) for i,row in enumerate(M)])+'</div>'
    return ret+'</div>'
def image(path,caption):
    data=base64.b64encode(path.read_bytes()).decode()
    return '<figure><img src="data:image/png;base64,'+data+'"><figcaption>'+html.escape(caption)+'</figcaption></figure>'
def error_table(rows,header='Caso'):
    return table([header,'Error LDA','Error QDA'],[[name,f"{r['error']['LDA']:.5f} ({100*r['error']['LDA']:.3f} %)",f"{r['error']['QDA']:.5f} ({100*r['error']['QDA']:.3f} %)"] for name,r in rows])
def code_html(text):
    return '<div class="code">'+highlight(text,PythonLexer(),HtmlFormatter())+'</div>'

CSS='''
@page { size:A4; margin:16mm 15mm 18mm; }
* { box-sizing:border-box; }
body { font-family:Arial,sans-serif; font-size:12.2pt; line-height:1.45; color:#20262d; margin:0; }
h1,h2,h3,h4 { color:#101820; line-height:1.2; break-after:avoid; }
h1 { font-size:30pt; margin:.6em 0; }
h2 { font-size:21pt; margin:0 0 .7em; }
h3 { font-size:12pt; letter-spacing:.08em; margin:1.2em 0 .55em; }
h4 { font-size:12pt; margin:.6em 0 .4em; }
p { margin:.5em 0 .8em; orphans:3; widows:3; }
a { color:#15598b; text-decoration:none; }
li { margin:.35em 0; }
.question { break-before:page; }
.question-text { font-weight:bold; font-size:13pt; line-height:1.5; }
.code-label { color:#145c91; border-bottom:2px solid #a9cde6; padding-bottom:5px; }
.results-label { color:#176544; border-bottom:2px solid #a5ceba; padding-bottom:5px; }
.explanation-label { color:#805217; border-bottom:2px solid #ddc7a5; padding-bottom:5px; }
.code { background:#f4f7fa; border:1px solid #cbd9e5; padding:10px 12px; margin-bottom:12px; }
pre { font-family:Consolas,'Courier New',monospace; font-size:9.1pt; line-height:1.37; white-space:pre-wrap; overflow-wrap:anywhere; margin:0; tab-size:4; }
p code,li code { font-family:Consolas,monospace; font-size:.9em; }
.code .highlight { background:transparent; }
.caption,figcaption { font-size:10.3pt; color:#505d69; margin:.4em 0 .8em; }
figure { margin:14px 0 20px; break-inside:avoid; }
figure img { max-width:100%; max-height:200mm; height:auto; width:auto; display:block; margin:auto; }
figcaption { text-align:center; }
table { width:100%; border-collapse:collapse; font-size:10.6pt; margin:12px 0 18px; }
thead { display:table-header-group; }
th,td { border:1px solid #d0d7df; padding:7px 9px; vertical-align:middle; text-align:left; }
th { background:#edf2f6; font-weight:bold; }
tr { break-inside:avoid; }
.matrix-pair { display:flex; gap:14px; break-inside:avoid; }
.matrix-pair > div { width:50%; }
.matrix-pair table { font-size:10.2pt; }
.matrix-pair td,.matrix-pair th { padding:6px; }
.matrix-pair th:first-child { font-size:9pt; }
#q3 table { margin:6px 0 8px; }
#q3 th,#q3 td { padding:4px 6px; }
#q3 .caption { margin:4px 0; }
#q3 h4 { margin:6px 0 4px; }
.formula.display { text-align:center; font-size:.93em; margin:16px 0; break-inside:avoid; }
.formula.inline { white-space:nowrap; }
.cover { break-after:page; }
.cover .subtitle { font-size:17pt; color:#405365; }
.small { font-size:10.7pt; color:#4c5863; }
.setup { break-after:page; }
.intro-index { columns:2; column-gap:24px; padding-left:22px; }
'''

def create():
    ns,cap=execute()
    rb=ns['resultados_bin']
    sections=[]
    for q in range(1,13):
        a='<section class="question" id="q'+str(q)+'"><h2>Q'+str(q)+' '+TITLES[q]+'</h2>'
        a+='<div class="question-text">'+markdown(QUESTIONS[q])+'</div>'
        a+='<h3 class="code-label">CÓDIGO</h3>'
        for block in BLOCKS[q]: a+=code_html(block)
        a+='<h3 class="results-label">RESULTADOS</h3>'
        if q==1: a+='<pre>'+html.escape(cap[q]['stdout'])+'</pre>'
        if q==2: a+=error_table([(f'{s} dB',r) for s,r in rb.items()],'SNR en TEST')
        if q==3:
            for s in [-3,-10]: a+='<h4>SNR '+str(s)+' dB</h4>'+matrices(rb[s],offset=0)
        if q==4:
            a+=table(['SNR','AUC LDA','AUC QDA'],[[f'{s} dB',f"{rb[s]['auc']['LDA']:.6f}",f"{rb[s]['auc']['QDA']:.6f}"] for s in [-3,-10]])
            a+=image(cap[q]['figures'][0],'ROC de TEST. Arriba: −3 dB. Abajo: −10 dB. La diagonal es la referencia aleatoria.')
        if q==5:
            a+=table(['SNR','D² 0 → 1','D² 1 → 0','Referencia poblacional'],[[f'{s} dB',f'{v[0]:.6f}',f'{v[1]:.6f}',f'{3+12*10**(s/10):.6f}'] for s,v in ns['distancias'].items()])
            a+='<p class="caption">Resultados corregidos con media por variable. Se muestran promedios de distancias cuadradas.</p>'
        if q in [6,7,12]:
            r=ns[{6:'r0',7:'r05',12:'r30'}[q]]
            a+=error_table([('TRAIN, 4000 muestras',r)])
            if q==12:
                a+='<p><strong>Nuevo sigma[0] = 1,5.</strong> Covarianza de la clase 1: [[0,75; 0,375], [0,375; 0,75]].</p>'
            a+=matrices(r,offset=1)
            a+=image(cap[q]['figures'][0],'Datos generados. Clases 1 a 4 corresponden a etiquetas de código 0 a 3.')
            a+=image(cap[q]['figures'][1],'Regiones predichas y fronteras de LDA y QDA. Puntos: clase real; fondo: clase predicha.')
        if q==8:
            a+=table(['Caso','Autovalores','Traza','Error LDA / QDA'],[
                ['ρ = 0','0,025 / 0,025','0,05','0,225 % / 0,200 %'],
                ['ρ = 0,5','0,0125 / 0,0375','0,05','0 % / 0 %']])
        if q==9: a+=error_table([(f"{r['snr']} dB",r) for r in [ns['r5'],ns['r10']]],'SNR nominal, TRAIN')
        if q==10:
            a+=table(['Clase','ρ','Autovalores teóricos','Autovalores muestrales'],[[k+1,ns['r10']['ro'][k], ' / '.join(f'{v:.6f}' for v in t),' / '.join(f'{v:.6f}' for v in e)] for k,(t,e) in enumerate(ns['autovalores'])])
            a+='<p class="caption">SNR = 10 dB, caso 3. Pares ordenados de menor a mayor. 1000 muestras por clase.</p>'
        if q==11:
            for j,snr in enumerate([5,10]): a+=image(cap[q]['figures'][j],f'SNR nominal {snr} dB. Izquierda: LDA. Derecha: QDA. Cada panel incluye las muestras y sus regiones de decisión.')
        a+='<h3 class="explanation-label">EXPLICACIÓN</h3>'+markdown(EXPLANATIONS[q])+'</section>'
        sections.append(a)
    cover='''<section class="cover"><h1>Lab1<br>MAP y datos gaussianos</h1>
<p class="subtitle">Report completo para estudiar</p>
<p>Las doce preguntas, su código y los resultados de las ejecuciones se reúnen aquí. El documento se puede estudiar sin abrir los notebooks: todas las funciones utilizadas aparecen completas.</p>
<p><strong>Orden de lectura:</strong> pregunta → código → resultados → explicación. Si quieres repetir los experimentos, ejecuta la preparación común y después los bloques de Q1 a Q12 en orden, en una misma sesión de Python.</p>
<p class="small">LC = LDA · QC = QDA · Parte 1: TEST independiente · Parte 2: TRAIN · Semillas: 5</p>
<h3>ÍNDICE</h3><ol class="intro-index">'''+''.join(f'<li><a href="#q{q}">Q{q} {TITLES[q]}</a></li>' for q in range(1,13))+'''</ol>
<p class="small">Estructura basada en Mlearn_lab1_report.docx. Enunciados traducidos al español. Q8 se interpreta como comparación de Q6 y Q7 según la guía. Se mantiene la numeración Q1 a Q12 del Word.</p></section>'''
    setup='<section class="setup"><h2>Preparación común</h2>'+markdown(r'''**Qué estudia la práctica.** Cada clase es una gaussiana, definida por una media $\mu_k$ y una covarianza $C_k$. La regla MAP elige la clase que maximiza su probabilidad posterior:

$$\widehat k=\arg\max_k P(k\mid x),\qquad P(k\mid x)\propto p(x\mid k)P(k).$$

LDA supone una covarianza común y genera fronteras lineales. QDA estima una covarianza por clase y permite fronteras cuadráticas. Las probabilidades previas son iguales en estos experimentos porque todas las clases tienen el mismo número de muestras.

**Importaciones necesarias.** Ejecuta este bloque una vez. Los bloques siguientes reutilizan las funciones y variables definidos en preguntas anteriores.''')+code_html(SETUP)+markdown('''**Procedencia del código.** Se ha reorganizado el flujo de los notebooks en funciones cortas para reunir aquí todas las ejecuciones. Los casos, tamaños de muestra y modelos son los de la asignatura. Se añade el código de autovalores de Q10; en Q5 se identifica la corrección de la media de Mahalanobis. Las mallas de dibujo se acotan a 300 × 300 para ahorrar memoria y se muestran regiones realmente predichas, sin cambiar los errores.

**Cómo interpretar las cifras.** El error es una proporción: 0,01 equivale a 1 %. En la parte 1 se entrena con 2000 puntos y se evalúa con otros 2000. En la parte 2 se entrena y evalúa con los mismos 4000 puntos. Un error TRAIN pequeño no garantiza buen resultado en datos nuevos.

**Etiquetas.** En la parte 1 se usan 0 y 1. En QPSK, las etiquetas 0, 1, 2 y 3 del código se presentan como clases 1, 2, 3 y 4 en las tablas y figuras.''')+'</section>'
    doc='<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Lab1 Report completo para estudiar</title><link rel="stylesheet" href="'+(K/'katex.min.css').as_uri()+'"><style>'+CSS+HtmlFormatter(style='friendly').get_style_defs('.highlight')+'</style><script src="'+(K/'katex.min.js').as_uri()+'"></script></head><body>'+cover+setup+''.join(sections)+'''
<script>
document.querySelectorAll('[data-math]').forEach(el=>katex.render(el.dataset.math,el,{displayMode:el.classList.contains('display'),throwOnError:false,strict:'ignore'}));
document.fonts.ready.then(()=>{
 document.querySelectorAll('.formula.display > .katex-display > .katex').forEach(el=>{
  const available=el.parentElement.parentElement.clientWidth;
  const width=el.getBoundingClientRect().width;
  if(width>available) el.style.fontSize=(100*available/width)+'%';
 });
 document.body.dataset.ready='true';
});
</script></body></html>'''
    htmlfile=T/'report.html';htmlfile.write_text(doc,encoding='utf-8')
    codefile=T/'codigo_del_report.py'
    codefile.write_text(SETUP+'\n\n'+'\n\n'.join(f'# Q{q} {TITLES[q]}\n'+'\n\n'.join(blocks) for q,blocks in BLOCKS.items()),encoding='utf-8')
    target=O/'Mlearn_lab1_report_estudio.pdf'
    profile=tempfile.mkdtemp(prefix='lab1_report_chrome_')
    cmd=['C:/Program Files/Google/Chrome/Application/chrome.exe','--headless','--disable-gpu','--no-first-run','--no-default-browser-check','--allow-file-access-from-files','--no-pdf-header-footer','--virtual-time-budget=5000','--user-data-dir='+profile,'--print-to-pdf='+str(target),htmlfile.as_uri()]
    result=subprocess.run(cmd,capture_output=True,text=True,timeout=150)
    assert result.returncode==0,result.stderr[-1000:]
    assert target.exists() and target.stat().st_size>200000
    print('PDF creado:',target,flush=True)
    return target

if __name__=='__main__':create()
