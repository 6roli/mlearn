import contextlib
import io
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path('Lab2/resuelto/.qa')
out.mkdir(exist_ok=True)
nb = json.loads(Path('Lab2/Mlearn_lab2_2_Synthetic_PCA_MDA.ipynb').read_text(encoding='utf8'))
results = {}
for snr in (10, 0):
    ns = {}
    for i in (2, 4, 6, 11):
        src = ''.join(nb['cells'][i]['source'])
        if i == 4:
            src = src.replace('SNR = 10', f'SNR = {snr}')
        exec(src, ns)
    result = {}
    for i, name in ((13, '3D'), (15, 'PCA2'), (19, 'PCA1'), (23, 'MDA2'), (27, 'MDA1')):
        with contextlib.redirect_stdout(io.StringIO()):
            exec(''.join(nb['cells'][i]['source']), ns)
        result[name] = {k: ns[k].tolist() for k in ('lda_error', 'qda_error', 'lda_cmat', 'qda_cmat')}
        if name != '3D':
            method, dim = name[:-1], int(name[-1])
            model = ns[method.lower()]
            result[name]['ratio'] = model.explained_variance_ratio_.tolist()
    fig, axs = plt.subplots(2, 2, figsize=(11, 7))
    for ax, (name, var, dim) in zip(axs.flat, [('PCA 2D', 'X_train_pca2', 2), ('PCA 1D', 'X_train_pca1', 1), ('MDA 2D', 'X_train_mda2', 2), ('MDA 1D', 'X_train_mda1', 1)]):
        X, y = ns[var], ns['y_train']
        for c in range(3):
            idx = y == c
            ax.scatter(X[idx, 0], X[idx, 1] if dim == 2 else y[idx], s=5, alpha=.35, label=f'class {c}')
        ax.set_title(f'{name} | SNR={snr} dB')
        ax.legend()
    fig.tight_layout()
    fig.savefig(out / f'projections_{snr}.png', dpi=120)
    plt.close(fig)
    results[str(snr)] = result
(out / 'metrics.json').write_text(json.dumps(results, indent=2), encoding='utf8')
for snr, result in results.items():
    print('SNR', snr)
    for name, data in result.items():
        print(name, 'LDA train/test', data['lda_error'], 'QDA train/test', data['qda_error'], 'ratio', data.get('ratio'))
