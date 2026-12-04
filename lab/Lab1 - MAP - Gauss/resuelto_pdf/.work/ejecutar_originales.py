import sys,os,json
from pathlib import Path
import nbformat
from nbclient import NotebookClient

W=Path(__file__).resolve().parent
LAB1=W.parents[1]
os.environ['IPYTHONDIR']=str(W/'ipython_originales')
os.environ['JUPYTER_RUNTIME_DIR']=str(W/'runtime_originales')
os.environ['MPLCONFIGDIR']=str(W/'mplconfig')
os.environ['PATH']=str(Path(sys.executable).parent)+os.pathsep+os.environ['PATH']
stats=[]
for part in [1,2]:
    path=LAB1/f'Mlearn_lab1_{part}.ipynb'
    nb=nbformat.read(path,as_version=4)
    if part==2:
        for i in [19,20]:
            nb.cells[i].source=nb.cells[i].source.replace('h = .001 # step size in the mesh',
                'h = .02 # Ajuste de memoria: original .001; solo cambia la resolución del dibujo')
    sources=[c.source for c in nb.cells]
    for c in nb.cells:
        if c.cell_type=='code': c.outputs=[];c.execution_count=None
    nbformat.write(nb,path)
    print('Ejecutando original:',path.name,flush=True)
    try:
        NotebookClient(nb,timeout=180,kernel_name='python3',resources={'metadata':{'path':str(LAB1)}}).execute()
    finally:
        nbformat.write(nb,path)
    assert sources==[c.source for c in nb.cells]
    code=[c for c in nb.cells if c.cell_type=='code']
    assert all(c.execution_count is not None for c in code)
    assert not any(o.output_type=='error' for c in code for o in c.outputs)
    images=sum('image/png' in o.get('data',{}) for c in code for o in c.outputs)
    stats.append({'notebook':path.name,'celdas':len(nb.cells),'codigo_ejecutado':len(code),'figuras':images})
    print('Ejecutado y guardado:',path.name,flush=True)
(W/'ORIGINALES_EJECUTADOS.json').write_text(json.dumps(stats,indent=2))
