import os, sys, json, copy, difflib
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'Lab1' / 'resuelto_pdf'
WORK = OUT / '.work'
os.environ['IPYTHONDIR'] = str(WORK / 'ipython')
os.environ['JUPYTER_RUNTIME_DIR'] = str(WORK / 'runtime')
os.environ['MPLCONFIGDIR'] = str(WORK / 'mplconfig')
os.environ['PATH'] = str(Path(sys.executable).parent) + os.pathsep + os.environ['PATH']
for d in ['ipython', 'runtime', 'mplconfig', 'resultados', 'figuras']:
    (WORK / d).mkdir(exist_ok=True, parents=True)

changes = []
def cell_source(cell):
    return cell.source

def build(part, cases):
    source = nbformat.read(ROOT / 'Lab1' / f'Mlearn_lab1_{part}.ipynb', as_version=4)
    nb = nbformat.v4.new_notebook()
    nb.metadata.kernelspec = {'name':'python3','display_name':'mlearn-lab0','language':'python'}
    nb.cells.append(nbformat.v4.new_markdown_cell(
        f'# Lab 1 Parte {part} Ejecuciones resueltas\n\n'
        'Código original y resultados reales de todas las ejecuciones requeridas. '
        'Cada celda modificada lleva la marca CAMBIO; las nuevas llevan AÑADIDO. '
        'Se conservan los notebooks originales fuera de esta carpeta.\n\n'
        + ('Q2 a Q5: test independiente con 1000 muestras por clase. Mahalanobis: media de distancias CUADRADAS, con covarianzas estimadas del test, como en el flujo original; se muestra también el cálculo heredado para comparar.' if part==1 else
           'Q6 a Q12: métricas sobre TRAIN, como en el notebook suministrado; 1000 muestras por clase. Clases 1 a 4 del report equivalen a etiquetas 0 a 3 del código. Q8 compara Q6 y Q7 siguiendo la guía. Q12 usa SNR 10 dB, ro=[0.5,0,-0.5,0.8] y sigma[0] *= 30.')))
    nb.cells.append(nbformat.v4.new_code_cell(
        '# AÑADIDO: comprobar el intérprete y las versiones utilizadas\n'
        'import sys, numpy, scipy, sklearn, matplotlib\n'
        'from pathlib import Path\n'
        f'WORK = Path({str(WORK)!r})\n'
        'print("Python:", sys.executable)\n'
        'print("Versiones:", sys.version.split()[0], "NumPy", numpy.__version__, "SciPy", scipy.__version__, "sklearn", sklearn.__version__, "matplotlib", matplotlib.__version__)'))
    for case_i, case in enumerate(cases):
        tag, snr, rho, factor = case
        title = f'{tag} SNR {snr} dB'
        if part==2: title += f' ro={rho} factor clase 1={factor}'
        nb.cells.append(nbformat.v4.new_markdown_cell('## Ejecución ' + title))
        nb.cells.append(nbformat.v4.new_code_cell(f'# AÑADIDO: identificador de esta ejecución\nRUN_TAG = {tag!r}\nSNR_DB = {snr}\nprint("Ejecución:", RUN_TAG, "SNR dB:", SNR_DB)'))
        for index, original_cell in enumerate(source.cells,1):
            if original_cell.cell_type == 'markdown':
                if case_i==0:
                    text=original_cell.source
                    if part==2 and index==17:
                        text='### Fronteras entre pares de clases LDA\n\nCAMBIO: se dibuja g_i(x)=g_j(x), limitado a las regiones donde ambas clases ganan a las demás. Las rectas g_i(x)=0 del original no son las fronteras multiclase.'
                    nb.cells.append(nbformat.v4.new_markdown_cell(text))
                continue
            old = original_cell.source
            code = old
            reasons=[]
            if part==1:
                if index==7:
                    code=f'# CAMBIO: SNR solicitado por Q2 a Q5\nSNR = {snr}'
                    reasons.append('SNR solicitado por el report: 3, 0, -3 y -10 dB; el comentario original decía 10 en lugar de -10.')
                if index==14:
                    code += '\n# CAMBIO: hacer reproducible también la permutación de filas\nnp.random.seed(5)'
                    reasons.append('Semilla para la permutación de NumPy, además de default_rng(seed=5).')
                if index==28:
                    code=code.replace("'LDA model means:',ldamodel.priors_", "'LDA model means:',ldamodel.means_").replace("'QDA model means:',qdamodel.priors_", "'QDA model means:',qdamodel.means_")
                    code='# CAMBIO: imprimir means_ en las líneas que anuncian medias\n'+code
                    reasons.append('Corregir dos print que mostraban priors_ en lugar de means_; no afecta a las predicciones.')
                if index==32:
                    code='''# CAMBIO: media por variable y distancias cuadradas sin matriz NxN
def mahalanobis(x=None, data=None, cov=None):
    x_minus_mu = x - np.mean(data, axis=0)
    if cov is None:
        cov = np.cov(data.T, ddof=1)
    solved = sp.linalg.solve(cov, x_minus_mu.T, assume_a='pos').T
    return np.einsum('ij,ij->i', x_minus_mu, solved)

xdata0 = X_train[y_train == 0]
xdata1 = X_train[y_train == 1]
mdist01 = np.mean(mahalanobis(xdata0, xdata1))
mdist10 = np.mean(mahalanobis(xdata1, xdata0))
print('Train D2 0 a 1:', mdist01)
print('Train D2 1 a 0:', mdist10)'''
                    reasons.append('np.mean(data) daba una media escalar incorrecta; usar axis=0. cov is None sustituye a if not cov. solve/einsum evita crear NxN; se conserva distancia cuadrada y promedio.')
                if index in (30,38):
                    code=code.replace('ax=ax[0])', "ax=ax[0], name='LDA')").replace('ax=ax[1])', "ax=ax[1], name='QDA')")
                    reasons.append('Leyendas ROC abreviadas para que no invadan los ejes.')
                if index==38:
                    code=code.replace('plt.show()', "fig.suptitle(f'ROC en test SNR {SNR_DB} dB')\nfig.tight_layout()\nfig.savefig(WORK / 'figuras' / f'{RUN_TAG}_roc.png', dpi=160, bbox_inches='tight')\nplt.show()")
                    reasons.append('Guardar ROC del test para insertarla en Q4.')
            else:
                if index==4:
                    code+='\n# CAMBIO: semilla de la permutación de filas\nnp.random.seed(5)'
                    reasons.append('Permutación reproducible con semilla 5.')
                if index==7:
                    code=code.replace('SNR = 10',f'SNR = {snr}').replace('#SNR = 5','# SNR dB para esta ejecución')
                    reasons.append('SNR 10 o 5 dB según las preguntas.')
                if index==9:
                    code=f'# CAMBIO: correlaciones por clase del caso solicitado\nro = {rho!r}'
                    reasons.append('Seleccionar caso 2 ro=0 / 0.5 o caso 3 [0.5,0,-0.5,0.8].')
                if index==10 and factor!=1:
                    code=code.replace('sigma = sig * np.array([1,1,1,1])','sigma = sig * np.array([1,1,1,1])\n# CAMBIO Q12: ANTES de construir M_covar\nsigma[0] *= 30')
                    reasons.append('Q12: multiplicar sigma[0] por 30 antes de construir la covarianza de clase 1.')
                if index==14:
                    code=code.replace("['tab:blue','tab:orange','tab:red','tab:green']", "['tab:blue','tab:orange','tab:green','tab:red']")
                    code=code.replace("label='class %d' %idclass", "label='Clase %d' %(idclass+1)")
                    code=code.replace('plt.title("simple 2D scatter plot")', "plt.title(f'QPSK SNR {SNR_DB} dB - {RUN_TAG}')\nplt.xlabel('Feature 1')\nplt.ylabel('Feature 2')")
                    code=code.replace('plt.show()',"fig.savefig(WORK / 'figuras' / f'{RUN_TAG}_scatter.png', dpi=160, bbox_inches='tight')\nplt.show()")
                    reasons.append('Guardar scatter para el report y usar clases 1 a 4 y colores coherentes con las regiones.')
                if index==18:
                    code='''# CAMBIO: fronteras LDA entre clases, donde sus discriminantes empatan
from itertools import combinations
fig, ax = plt.subplots(figsize=(7, 6))
colors = ['tab:blue', 'tab:orange', 'tab:green', 'tab:red']
for k, color in enumerate(colors):
    ax.scatter(X_train[y_train == k, 0], X_train[y_train == k, 1],
               s=8, alpha=0.35, color=color, label=f'Clase {k+1}')
lo = X_train.min(axis=0) - 0.25
hi = X_train.max(axis=0) + 0.25
for i, j in combinations(range(4), 2):
    w = lda.coef_[i] - lda.coef_[j]
    b = lda.intercept_[i] - lda.intercept_[j]
    if abs(w[1]) > 1e-12:
        u = np.linspace(lo[0], hi[0], 1200)
        v = -(b + w[0]*u) / w[1]
    else:
        v = np.linspace(lo[1], hi[1], 1200)
        u = np.full_like(v, -b / w[0])
    pts = np.column_stack([u, v])
    scores = lda.decision_function(pts)
    active = (scores[:, i] >= scores.max(axis=1)-1e-8)
    ax.plot(np.where(active, u, np.nan), np.where(active, v, np.nan), 'k-', lw=1)
ax.set(xlim=(lo[0], hi[0]), ylim=(lo[1], hi[1]),
       xlabel='Feature 1', ylabel='Feature 2', title='Fronteras LDA entre clases')
ax.legend()
fig.tight_layout()
fig.savefig(WORK / 'figuras' / f'{RUN_TAG}_fronteras_lda.png', dpi=160)
plt.show()'''
                    reasons.append('Sustituir rectas g_i=0 por fronteras g_i=g_j activas; no cambia las predicciones ni los errores.')
                if index in (20,21):
                    model='lda' if index==20 else 'qda'
                    code=f'''# CAMBIO: malla de visualización acotada y clases con colores coherentes
from matplotlib.colors import ListedColormap
model = {model}
grid_x = np.linspace(X_train[:, 0].min()-0.5, X_train[:, 0].max()+0.5, 300)
grid_y = np.linspace(X_train[:, 1].min()-0.5, X_train[:, 1].max()+0.5, 300)
xx, yy = np.meshgrid(grid_x, grid_y)
Z = model.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
fig, ax = plt.subplots(figsize=(7, 6))
colors = ['tab:blue', 'tab:orange', 'tab:green', 'tab:red']
ax.contourf(xx, yy, Z, levels=[-0.5,0.5,1.5,2.5,3.5],
            cmap=ListedColormap(colors), alpha=0.18)
ax.contour(xx, yy, Z, levels=[0.5,1.5,2.5], colors='black', linewidths=0.7)
for k, color in enumerate(colors):
    ax.scatter(X_train[y_train==k, 0], X_train[y_train==k, 1],
               s=8, alpha=0.45, color=color, label=f'Clase {{k+1}}')
ax.set(xlabel='Feature 1', ylabel='Feature 2',
       title=f'{model.upper()} SNR {{SNR_DB}} dB - {{RUN_TAG}}')
ax.legend()
fig.tight_layout()
fig.savefig(WORK / 'figuras' / f'{{RUN_TAG}}_{model}.png', dpi=160)
plt.show()'''
                    reasons.append('Malla 300x300 en lugar de paso 0.001 (evita millones de puntos, especialmente en Q12); misma clasificación. Colores y etiquetas consistentes.')
            if code!=old:
                code='# CAMBIO respecto a la celda original '+str(index)+'\n'+code
                if case_i==0 or index in ([7] if part==1 else [7,9,10]):
                    changes.append({'parte':part,'ejecucion':tag,'celda_original':index,'motivos':reasons,'diff':'\n'.join(difflib.unified_diff(old.splitlines(),code.splitlines(),fromfile='original',tofile='resuelto',lineterm=''))})
            newcell=nbformat.v4.new_code_cell(code)
            newcell.metadata['lab_original_cell']=index
            newcell.metadata['lab_changed']=code!=old
            nb.cells.append(newcell)
        extra=PART1_RESULTS if part==1 else PART2_RESULTS
        nb.cells.append(nbformat.v4.new_code_cell(extra))
    path=OUT / f'Mlearn_lab1_{part}_ejecutado.ipynb'
    nbformat.write(nb,path)
    print('Ejecutando',path.name, len(nb.cells), 'celdas',flush=True)
    client=NotebookClient(nb, timeout=180, kernel_name='python3', resources={'metadata':{'path':str(OUT)}})
    try:
        client.execute()
    finally:
        nbformat.write(nb,path)
    print('Finalizado',path.name,flush=True)

PART1_RESULTS='''# AÑADIDO: resumen verificable de Q2 a Q5 y comparación con Mahalanobis original
import json
from sklearn.metrics import roc_auc_score
from scipy.stats import norm
x0, x1 = X_test[y_test==0], X_test[y_test==1]
def legacy_d2(x, data):
    z = x - np.mean(data)  # Media escalar del notebook original
    return np.mean(np.einsum('ij,ij->i', z, np.linalg.solve(np.cov(data.T), z.T).T))
result = {
    'snr_db': SNR_DB,
    'lda_error': float(1-accuracy_score(y_test, y_test_lda)),
    'qda_error': float(1-accuracy_score(y_test, y_test_qda)),
    'lda_cm': confusion_matrix(y_test,y_test_lda).tolist(),
    'qda_cm': confusion_matrix(y_test,y_test_qda).tolist(),
    'lda_auc': float(roc_auc_score(y_test,lda.decision_function(X_test))),
    'qda_auc': float(roc_auc_score(y_test,qda.decision_function(X_test))),
    'md2_01': float(np.mean(mahalanobis(x0,x1))),
    'md2_10': float(np.mean(mahalanobis(x1,x0))),
    'legacy_md2_01': float(legacy_d2(x0,x1)),
    'legacy_md2_10': float(legacy_d2(x1,x0)),
    'theory_mean_md2': float(3+12*10**(SNR_DB/10)),
    'bayes_error': float(norm.cdf(-np.sqrt(3*10**(SNR_DB/10))))
}
(WORK/'resultados'/f'{RUN_TAG}.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
'''

PART2_RESULTS='''# AÑADIDO Q10: autovalores teóricos y empíricos, con scipy.linalg.eigvals
# Y resumen de métricas TRAIN para Q6 a Q12 (mismo conjunto que el original).
import json
from scipy.linalg import eigvals
sample_cov = [np.cov(X_train[y_train==k].T, ddof=1) for k in range(4)]
theoretical = [np.sort([sigma[k]/2*(1-ro[k]), sigma[k]/2*(1+ro[k])]) for k in range(4)]
empirical = [np.sort(eigvals(c).real) for c in sample_cov]
result = {
    'snr_db': SNR_DB, 'ro': ro, 'sigma': sigma.tolist(),
    'covariance': M_covar.tolist(),
    'lda_error': float(1-accuracy_score(y_train,y_tpred_lda)),
    'qda_error': float(1-accuracy_score(y_train,y_tpred_qda)),
    'lda_cm': confusion_matrix(y_train,y_tpred_lda).tolist(),
    'qda_cm': confusion_matrix(y_train,y_tpred_qda).tolist(),
    'theoretical_eigenvalues': [v.tolist() for v in theoretical],
    'empirical_eigenvalues': [v.tolist() for v in empirical]
}
for k in range(4):
    print(f'Clase {k+1}: teóricos {theoretical[k]}, empíricos {empirical[k]}')
print('Errores TRAIN LDA / QDA:', result['lda_error'], result['qda_error'])
print('Sigma:', sigma)
(WORK/'resultados'/f'{RUN_TAG}.json').write_text(json.dumps(result,indent=2))
'''

if __name__=='__main__':
    build(1,[(f'p1_snr_{s}',s,None,1) for s in [3,0,-3,-10]])
    build(2,[('p2_rho0',10,[0,0,0,0],1),('p2_rho05',10,[0.5]*4,1),
             ('p2_caso3_5',5,[0.5,0,-0.5,0.8],1),('p2_caso3_10',10,[0.5,0,-0.5,0.8],1),
             ('p2_sigma30',10,[0.5,0,-0.5,0.8],30)])
    (WORK/'cambios.json').write_text(json.dumps(changes,indent=2,ensure_ascii=False),encoding='utf-8')
    (OUT/'CAMBIOS.md').write_text('# Cambios en las copias resueltas\n\nOriginales conservados. Q8 compara Q6 y Q7 siguiendo la guía.\n\n'+ '\n\n'.join(
        f"## Parte {c['parte']} {c['ejecucion']} celda {c['celda_original']}\n"+'\n'.join(c['motivos'])+'\n\n```diff\n'+c['diff']+'\n```' for c in changes),encoding='utf-8')
