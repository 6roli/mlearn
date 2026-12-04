import copy, json, os, sys
from pathlib import Path
import nbformat
from nbclient import NotebookClient

W=Path(__file__).resolve().parent
O=W.parent
R=O.parent
os.environ['IPYTHONDIR']=str(W/'ipython_estudio')
os.environ['JUPYTER_RUNTIME_DIR']=str(W/'runtime_estudio')
os.environ['MPLCONFIGDIR']=str(W/'mplconfig')
os.environ['PATH']=str(Path(sys.executable).parent)+os.pathsep+os.environ['PATH']

def md(text):
    c=nbformat.v4.new_markdown_cell('### NOTA AÑADIDA POR CODEX\n\n'+text)
    c.metadata['estudio_tipo']='nota_anadida'
    return c
def code(text):
    c=nbformat.v4.new_code_cell('# CÓDIGO AÑADIDO POR CODEX\n'+text)
    c.metadata['estudio_tipo']='codigo_anadido'
    return c

P1_FUNCTION='''# Ejecuciones adicionales del mismo experimento para Q2 a Q5.
# El bloque original anterior permanece sin cambios.
from sklearn.metrics import roc_auc_score

def distancia_cuadrada_corregida(x, referencia):
    # Media por variable: corrección explicada, sin sustituir la función original.
    z = x - referencia.mean(axis=0)
    C = np.cov(referencia.T, ddof=1)
    return np.einsum('ij,ij->i', z, np.linalg.solve(C, z.T).T).mean()

def ejecutar_parte1(snr_db):
    rng_local = np.random.default_rng(5)
    shuffle = np.random.RandomState(5)
    medias = 0.5 * np.array([[1,1,1],[-1,-1,-1]]) / np.sqrt(3)
    C = (0.25 / (10**(snr_db/10)) / 3) * np.eye(3)
    y = np.repeat([0,1], 1000)
    def generar():
        X = np.vstack([rng_local.multivariate_normal(m, C, 1000) for m in medias])
        orden = shuffle.permutation(len(X))
        return X[orden], y[orden]
    Xtr, ytr = generar()
    Xte, yte = generar()
    modelos = [LinearDiscriminantAnalysis(solver='svd', store_covariance=True),
               QuadraticDiscriminantAnalysis(store_covariance=True)]
    resultado = {'snr_db': snr_db}
    fig, axs = plt.subplots(1, 2, figsize=(10, 4))
    for nombre, modelo, ax in zip(['LDA','QDA'], modelos, axs):
        modelo.fit(Xtr, ytr)
        pred = modelo.predict(Xte)
        err = 1 - accuracy_score(yte, pred)
        cm = confusion_matrix(yte, pred)
        auc = roc_auc_score(yte, modelo.decision_function(Xte))
        resultado[nombre.lower()+'_error'] = float(err)
        print(f'{nombre} | SNR={snr_db} dB | error TEST={err:.4f} | AUC={auc:.6f}')
        print('Matriz de confusión (filas reales, columnas predichas):')
        print(cm)
        RocCurveDisplay.from_estimator(modelo, Xte, yte, ax=ax, name=nombre)
        ax.set_title(nombre)
    fig.suptitle(f'ROC sobre TEST · SNR {snr_db} dB')
    fig.tight_layout()
    plt.show()
    x0, x1 = Xte[yte==0], Xte[yte==1]
    print('Mahalanobis ORIGINAL (media de distancias cuadradas):')
    print('0 a 1:', float(np.mean(mahalanobis(x=x0, data=x1))))
    print('1 a 0:', float(np.mean(mahalanobis(x=x1, data=x0))))
    print('Mahalanobis CORREGIDO (media por variable, función añadida):')
    print('0 a 1:', float(distancia_cuadrada_corregida(x0, x1)))
    print('1 a 0:', float(distancia_cuadrada_corregida(x1, x0)))
    return resultado
'''

P2_FUNCTION='''# Repetición del flujo original para los casos de Q7, Q9 y Q12.
# Las métricas siguen siendo de TRAIN, como en el notebook suministrado.
from matplotlib.colors import ListedColormap

def ejecutar_parte2(snr_db, correlaciones, factor_sigma0=1):
    rng_local = np.random.default_rng(5)
    shuffle = np.random.RandomState(5)
    medias = 0.5 * np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
    sigma_local = (0.5 / 10**(snr_db/10)) * np.ones(4)
    sigma_local[0] *= factor_sigma0  # Q12: aplicar ANTES de construir las matrices.
    covarianzas = np.array([
        sigma_local[k]/2 * np.array([[1, correlaciones[k]], [correlaciones[k], 1]])
        for k in range(4)
    ])
    X = np.vstack([rng_local.multivariate_normal(medias[k], covarianzas[k], 1000)
                   for k in range(4)])
    y = np.repeat(np.arange(4), 1000)
    orden = shuffle.permutation(len(X))
    X, y = X[orden], y[orden]
    modelos = [LinearDiscriminantAnalysis(solver='svd', store_covariance=True),
               QuadraticDiscriminantAnalysis(store_covariance=True)]
    colores = ['tab:blue','tab:orange','tab:red','tab:green']
    resultado = {'snr_db': snr_db, 'X': X, 'y': y,
                 'sigma': sigma_local, 'cov': covarianzas, 'ro': correlaciones}
    print(f'SNR nominal: {snr_db} dB; ro={correlaciones}; factor sigma[0]={factor_sigma0}')
    print('sigma:', sigma_local)
    print('Covarianzas:', covarianzas)
    fig, ax = plt.subplots(figsize=(6, 5))
    for k, color in enumerate(colores):
        ax.scatter(X[y==k,0], X[y==k,1], color=color, s=8, alpha=0.4, label=f'class {k}')
    ax.set(title=f'Datos QPSK · SNR {snr_db} dB', xlabel='Feature 0', ylabel='Feature 1')
    ax.legend()
    fig.tight_layout()
    plt.show()
    gx = np.linspace(X[:,0].min()-0.5, X[:,0].max()+0.5, 300)
    gy = np.linspace(X[:,1].min()-0.5, X[:,1].max()+0.5, 300)
    xx, yy = np.meshgrid(gx, gy)
    for nombre, modelo in zip(['LDA','QDA'], modelos):
        modelo.fit(X, y)
        pred = modelo.predict(X)
        err = 1 - accuracy_score(y, pred)
        resultado[nombre.lower()+'_error'] = float(err)
        print(f'{nombre} | error TRAIN={err:.5f} ({100*err:.3f} %)')
        print('Matriz de confusión (filas reales, columnas predichas):')
        print(confusion_matrix(y, pred))
        Z = modelo.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
        fig, ax = plt.subplots(figsize=(6, 5))
        ax.contourf(xx, yy, Z, levels=[-0.5,0.5,1.5,2.5,3.5],
                    cmap=ListedColormap(colores), alpha=0.18)
        ax.contour(xx, yy, Z, levels=[0.5,1.5,2.5], colors='black', linewidths=0.6)
        for k, color in enumerate(colores):
            ax.scatter(X[y==k,0], X[y==k,1], color=color, s=8, alpha=0.4, label=f'class {k}')
        ax.set(title=f'{nombre} · SNR {snr_db} dB · factor sigma[0]={factor_sigma0}',
               xlabel='Feature 0', ylabel='Feature 1')
        ax.legend()
        fig.tight_layout()
        plt.show()
    return resultado
'''

def build(part):
    source=nbformat.read(R/f'Mlearn_lab1_{part}.ipynb',as_version=4)
    nb=copy.deepcopy(source)
    cells=[]
    for i,original in enumerate(source.cells,1):
        c=copy.deepcopy(original)
        c.metadata['estudio_tipo']='original'
        c.metadata['estudio_celda_original']=i
        if c.cell_type=='code':
            c.outputs=[]; c.execution_count=None
        if part==2 and i in (20,21):
            cells.append(md(f'**Único ajuste dentro del código original, celda {i}:** se sustituye `h = .001` por `h = .02` en la malla de visualización para evitar millones de puntos. El entrenamiento y los errores no cambian. El resto de esta celda se conserva.'))
            c.source=c.source.replace('h = .001 # step size in the mesh',
                'h = .02 # CAMBIO AÑADIDO POR CODEX: solo resolución de dibujo; original .001')
            c.metadata['estudio_tipo']='original_ajuste_malla'
        cells.append(c)
        if i==1:
            cells.append(md('El contenido suministrado por la asignatura se conserva a continuación, en su orden original, con las salidas de una ejecución. Toda explicación o código que yo añado está marcado **AÑADIDO POR CODEX**. Al terminar el contenido original hay un apéndice con las ejecuciones adicionales que pide el report.'))
            cells.append(code('import numpy as np\nnp.random.seed(5)  # Reproducir también el barajado, además de la semilla original.'))
        if part==1 and i==28:
            cells.append(md('El código original imprime `priors_` en las líneas tituladas “model means”. Se ha conservado tal cual: esos valores son probabilidades previas, no medias. Las medias se consultan con `ldamodel.means_` y `qdamodel.means_`. Esta errata de impresión no afecta al entrenamiento.'))
        if part==1 and i==32:
            cells.append(md('La función original devuelve **distancias cuadradas** y usa `np.mean(data)`, una media escalar. Se conserva su código y su salida. Al final se añade, con otro nombre, el cálculo usando la media de cada variable (`axis=0`) para distinguir ambos resultados.'))
        if part==2 and i==18:
            cells.append(md('Las rectas de esta figura original resuelven `g_i(x)=0`; en un problema multiclase la frontera entre i y j satisface `g_i(x)=g_j(x)`. Se conserva la figura original para poder estudiar el notebook tal como se entregó. Los mapas de regiones que aparecen después sí representan las clases predichas por LDA y QDA.'))
    nb.cells=cells
    if part==1:
        nb.cells += [md('**APÉNDICE AÑADIDO — Ejecuciones del report Q2 a Q5.**\n\nLa ejecución original anterior corresponde a **SNR = 3 dB**. Las tres ejecuciones siguientes cambian la SNR a **0, −3 y −10 dB** y repiten el mismo entrenamiento y test independiente (1000 muestras por clase en cada conjunto). Los valores `SNR` de las celdas originales se conservan. Las ROC y las matrices que siguen son de **TEST**.'),
                     code(P1_FUNCTION),
                     md('**Complemento de Q5 para la ejecución original de 3 dB.** La tabla del report resuelto usa la media por variable. La salida original se conserva arriba y aquí se muestra el cálculo corregido, sin reemplazar la función de la asignatura.'),
                     code("print('Medias reales de los modelos:')\nprint('LDA:', ldamodel.means_)\nprint('QDA:', qdamodel.means_)\nx0, x1 = X_test[y_test==0], X_test[y_test==1]\nprint('SNR 3 dB · D² corregida 0 a 1:', distancia_cuadrada_corregida(x0,x1))\nprint('SNR 3 dB · D² corregida 1 a 0:', distancia_cuadrada_corregida(x1,x0))")]
        for snr in [0,-3,-10]:
            nb.cells += [md(f'**Ejecución adicional — SNR = {snr} dB.**\n\nMismo modelo generador, mismas medias, misma semilla y mismo tamaño de train/test. Solo cambia el ruido mediante la SNR. Se muestran errores, matrices de confusión, ROC y las dos versiones de Mahalanobis. A menor SNR, observa el aumento del error y cómo la ROC se acerca a la diagonal.'),
                         code(f"resultado_snr_{str(snr).replace('-','menos')} = ejecutar_parte1({snr})")]
    else:
        nb.cells += [md('**APÉNDICE AÑADIDO — Ejecuciones Q7 a Q12.**\n\nLa ejecución original anterior corresponde a **SNR = 10 dB, ro = [0,0,0,0]**, necesaria para Q6. Aquí se ejecutan los otros cuatro casos del report. Se mantiene la evaluación sobre **TRAIN** de la asignatura (4000 muestras). `class 0` a `class 3` equivalen a las clases 1 a 4 del report.\n\nQ8 contiene una referencia circular en el Word; siguiendo la guía, se compara Q6 con Q7.'),code(P2_FUNCTION)]
        cases=[('Q7 — Covarianza común con correlación 0,5',10,[.5]*4,1,'rho05'),
               ('Q9 y Q11 — Covarianzas distintas a 5 dB',5,[.5,0,-.5,.8],1,'caso3_5'),
               ('Q9 a Q11 — Covarianzas distintas a 10 dB',10,[.5,0,-.5,.8],1,'caso3_10'),
               ('Q12 — Covarianza de la clase 1 multiplicada por 30',10,[.5,0,-.5,.8],30,'sigma30')]
        for title,snr,rho,factor,name in cases:
            nb.cells += [md(f'**{title}.**\n\nParámetros: SNR nominal = {snr} dB, `ro = {rho}`, factor aplicado a `sigma[0]` = {factor}. Se muestran los datos, los errores de entrenamiento, las matrices de confusión y los mapas de regiones de LDA y QDA.'),
                         code(f'resultado_{name} = ejecutar_parte2({snr}, {rho}, factor_sigma0={factor})')]
            if name=='caso3_10':
                nb.cells += [md('**Código nuevo solicitado expresamente en Q10.**\n\nPara SNR = 10 dB se calculan autovalores con `scipy.linalg.eigvals` y se comparan con los teóricos de Q1. `sigma[k]` representa la varianza total σ², y cada covarianza es `(sigma[k]/2) * [[1,ro[k]],[ro[k],1]]`. Las longitudes de los semiejes dependen de la raíz cuadrada de los autovalores.'),
                    code("from scipy.linalg import eigvals\nr = resultado_caso3_10\nfor k in range(4):\n    cov_muestral = np.cov(r['X'][r['y']==k].T, ddof=1)\n    empiricos = np.sort(eigvals(cov_muestral).real)\n    teoricos = np.sort(r['sigma'][k]/2 * np.array([1-r['ro'][k], 1+r['ro'][k]]))\n    print(f'Clase {k+1}: teóricos={teoricos}, empíricos={empiricos}')")]
        nb.cells += [md('**Nota sobre Q12.** `sigma[0]` pasa de 0,05 a 1,5 antes de construir la covarianza, por lo que la matriz de la clase 1 es `[[0.75,0.375],[0.375,0.75]]`. El valor 10 dB es la SNR nominal previa al cambio de esa clase; las otras tres covarianzas se conservan.')]
    nb.metadata.kernelspec={'display_name':'mlearn-lab0','name':'python3','language':'python'}
    # Comprobar que todas las celdas originales siguen presentes y ordenadas.
    preserved=[c for c in nb.cells if 'estudio_celda_original' in c.metadata]
    assert len(preserved)==len(source.cells)
    for orig,c in zip(source.cells,preserved):
        if c.metadata.estudio_tipo=='original_ajuste_malla':
            assert c.source.replace('h = .02 # CAMBIO AÑADIDO POR CODEX: solo resolución de dibujo; original .001','h = .001 # step size in the mesh')==orig.source
        else: assert c.source==orig.source
    dest=O/f'Mlearn_lab1_{part}_ejecutado.ipynb'
    nbformat.write(nb,dest)
    print('Ejecutando notebook con contexto original:',dest.name,flush=True)
    try:
        NotebookClient(nb,timeout=180,kernel_name='python3',resources={'metadata':{'path':str(O)}}).execute()
    finally: nbformat.write(nb,dest)
    assert all(c.execution_count is not None for c in nb.cells if c.cell_type=='code')
    print('Terminado:',dest.name,flush=True)

if __name__=='__main__':
    build(1)
    build(2)
