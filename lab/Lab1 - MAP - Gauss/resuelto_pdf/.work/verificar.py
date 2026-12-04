import sys,json,hashlib
from pathlib import Path
W=Path(__file__).resolve().parent
O=W.parent
sys.path.insert(0,str(W/'packages'))
import pymupdf as fitz
from PIL import Image,ImageOps,ImageDraw
import nbformat
qa=W/'qa';qa.mkdir(exist_ok=True)
report=[]
for part in [1,2]:
    nb=nbformat.read(O/f'Mlearn_lab1_{part}_ejecutado.ipynb',as_version=4)
    cc=[c for c in nb.cells if c.cell_type=='code']
    assert all(c.execution_count is not None for c in cc)
    assert not any(o.output_type=='error' for c in cc for o in c.outputs)
    countimg=sum('image/png' in o.get('data',{}) for c in cc for o in c.outputs)
    p=O/f'Lab1_parte{part}_ejecuciones.pdf'
    doc=fitz.open(p)
    assert sum(len(pg.get_images()) for pg in doc)==countimg
    text='\n'.join(pg.get_text() for pg in doc)
    assert 'CAMBIO' in text and 'AÑADIDO' in text
    assert sum(len(__import__('re').findall(r'In \[\d+\]',pg.get_text())) for pg in doc)==len(cc)
    outside=[]
    for n,page in enumerate(doc,1):
        for b in page.get_text('blocks'):
            x0,y0,x1,y1,*_=b
            if x0<15 or x1>page.rect.width-15 or y0<15 or y1>page.rect.height-10: outside.append(n)
    assert not outside, outside
    report.append({'archivo':p.name,'paginas':len(doc),'celdas_ejecutadas':len(cc),'figuras':countimg,'verificacion':'OK'})
    for start in range(0,len(doc),12):
        sheet=Image.new('RGB',(1680,1900),'#b9bdc4')
        draw=ImageDraw.Draw(sheet)
        for j in range(min(12,len(doc)-start)):
            page=doc[start+j]
            pix=page.get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False)
            im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
            im.save(qa/f'parte{part}_page-{start+j+1}.png')
            thumb=ImageOps.contain(im,(405,585))
            x=(j%4)*420+7;y=(j//4)*630+25
            sheet.paste(thumb,(x,y));draw.text((x,y-18),f'Parte {part} página {start+j+1}',fill='black')
        sheet.save(qa/f'parte{part}_contact-{start//12+1}.png')
for p in sorted((W/'resultados').glob('*.json')):
    r=json.loads(p.read_text())
    n=2000 if p.name.startswith('p1') else 4000
    for m in ['lda','qda']:
        cm=r[m+'_cm'];err=(n-sum(cm[k][k] for k in range(len(cm))))/n
        assert abs(err-r[m+'_error'])<1e-12
        assert all(sum(row)==1000 for row in cm)
r=json.loads((W/'resultados/p2_sigma30.json').read_text())
assert abs(r['sigma'][0]-1.5)<1e-12
assert r['qda_error'] < r['lda_error']
(W/'qa_resultados.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
