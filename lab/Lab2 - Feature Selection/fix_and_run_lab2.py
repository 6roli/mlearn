"""Correct compatibility/plotting issues and execute both Lab 2 notebooks."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parent


def run(path):
    nb = nbformat.read(path, as_version=4)
    if 'lab2_1_' in path.name:
        for cell in nb.cells:
            if cell.cell_type == 'code':
                cell.source = cell.source.replace(
                    "plt.cm.get_cmap('jet', 10)", "plt.get_cmap('jet', 10)"
                )
        # The first point in the cumulative curve corresponds to one component.
        nb.cells[32].source = nb.cells[32].source.replace(
            'plt.plot(np.cumsum(pca.explained_variance_ratio_))',
            'plt.plot(np.arange(1, pca.n_components_ + 1),\n'
            '         np.cumsum(pca.explained_variance_ratio_))'
        )
    else:
        # H @ H.T is real symmetric; eigh guarantees real eigenvectors.
        nb.cells[4].source = nb.cells[4].source.replace(
            'np.linalg.eig(', 'np.linalg.eigh('
        )
        for i in (19, 27):
            nb.cells[i].source = nb.cells[i].source.replace(
                'first two components', 'first component'
            )
        # Bound the grid size: MDA coordinates have a different scale to PCA.
        for i in (17, 25):
            nb.cells[i].source = nb.cells[i].source.replace(
                'h = .01 # step size in the mesh',
                'grid_size = 400 # points per axis for the decision boundaries'
            ).replace(
                'np.arange(x_min, x_max, h)',
                'np.linspace(x_min, x_max, grid_size)'
            ).replace(
                'np.arange(y_min, y_max, h)',
                'np.linspace(y_min, y_max, grid_size)'
            )
        # A one-dimensional projection belongs on a single axis, not a diagonal.
        for i, method in ((21, 'PCA'), (29, 'MDA')):
            nb.cells[i].source = f'''# {method} 1D: class distributions on the projected axis
X = X_train_{method.lower()}1
fig, ax = plt.subplots(figsize=(10, 3))
colors = ['r', 'g', 'b']
for idc in range(n_classes):
    idx = y_train == idc
    ax.scatter(X[idx, 0], np.zeros(idx.sum()), color=colors[idc],
               label=f'class {{idc}}', alpha=0.25)
ax.set_xlabel('{method} component 1')
ax.set_yticks([])
ax.set_title('{method} 1D')
ax.legend()
plt.tight_layout()
plt.show()'''
    for cell in nb.cells:
        if cell.cell_type == 'code':
            cell.outputs = []
            cell.execution_count = None
    nb.metadata.kernelspec = {
        'display_name': 'Python 3', 'language': 'python', 'name': 'python3'
    }
    nbformat.write(nb, path)
    print(f'Executing {path.name}', flush=True)
    client = NotebookClient(
        nb, timeout=600, resources={'metadata': {'path': str(path.parent)}},
        kernel_name='python3',
        on_cell_executed=lambda cell_index, **kwargs: print(
            f'  Cell {cell_index} completed', flush=True
        ),
    )
    try:
        client.execute()
    finally:
        nbformat.write(nb, path)
    code = [c for c in nb.cells if c.cell_type == 'code']
    errors = [o for c in code for o in c.outputs if o.output_type == 'error']
    assert not errors
    assert all(c.execution_count is not None for c in code)
    images = sum('image/png' in o.get('data', {}) for c in code for o in c.outputs)
    print(f'OK: {len(code)} executed cells, {images} saved plots, no errors', flush=True)


if __name__ == '__main__':
    import sys
    for path in sorted((ROOT / 'Lab2').glob('*lab2_[12]_*.ipynb')):
        if len(sys.argv) == 1 or sys.argv[1] in path.name:
            run(path)
