import sys,re,json
from pathlib import Path
W=Path(__file__).resolve().parent
O=W.parent
sys.path.insert(0,str(W/'packages'))
import pymupdf as fitz
from PIL import Image,ImageOps,ImageDraw
import nbformat
Q=W/'qa_estudio';Q.mkdir(exist_ok=True)
stats=[]
for part in [1,2]:
    nb=nbformat.read(O/f'Mlearn_lab1_{part}_ejecutado.ipynb',as_version=4)
    src=nbformat.read(O.parent/f'Mlearn_lab1_{part}.ipynb',as_version=4)
    original=[c for c in nb.cells if 'estudio_celda_original' in c.metadata]
    assert len(original)==len(src.cells)
    for old,new in zip(src.cells,original):
        if new.metadata.estudio_tipo=='original_ajuste_malla':
            assert new.source.replace('h = .02 # CAMBIO AÑADIDO POR CODEX: solo resolución de dibujo; original .001','h = .001 # step size in the mesh')==old.source
        else: assert old.source==new.source
    code=[c for c in nb.cells if c.cell_type=='code']
    assert all(c.execution_count is not None for c in code)
    assert all(o.output_type!='error' for c in code for o in c.outputs)
    img=sum('image/png' in o.get('data',{}) for c in code for o in c.outputs)
    pdf=fitz.open(O/f'Lab1_parte{part}_estudio.pdf')
    text='\n'.join(pg.get_text() for pg in pdf)
    assert 'MATHPLACEHOLDER' not in text and 'KaTeX parse error' not in text
    assert 'APÉNDICE AÑADIDO' in text and 'NOTA AÑADIDA POR CODEX' in text
    pdf_images=sum(len(pg.get_images()) for pg in pdf)
    assert pdf_images==img,(pdf_images,img)
    prompts=re.findall(r'In\s*\[\d+\]',text)
    assert len(prompts)==len(code),(len(prompts),len(code))
    if part==1:
        for fragment in ['The Features matrix','The target array','Estimator API','Mahalanobis','special case of QDA','0.2890','0.2925']:
            assert fragment in text,fragment
    else:
        for fragment in ['0.12700','0.04875','scipy.linalg.eigvals','Eigenvalues of the covariance matrix']:
            assert fragment in text,fragment
    overflow=[]
    for i,page in enumerate(pdf,1):
        for b in page.get_text('blocks'):
            if b[0]<15 or b[2]>page.rect.width-15: overflow.append((i,b[:4]))
        pix=page.get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False)
        pix.save(Q/f'parte{part}_page-{i}.png')
    assert not overflow,overflow
    for start in range(0,len(pdf),9):
        sheet=Image.new('RGB',(1500,2100),'#c3c8d0')
        draw=ImageDraw.Draw(sheet)
        for j in range(min(9,len(pdf)-start)):
            im=ImageOps.contain(Image.open(Q/f'parte{part}_page-{start+j+1}.png'),(480,670))
            x=(j%3)*500+5;y=(j//3)*700+25
            sheet.paste(im,(x,y));draw.text((x,y-18),f'Parte {part} pagina {start+j+1}',fill='black')
        sheet.save(Q/f'parte{part}_contact-{start//9+1}.png')
    stats.append({'parte':part,'celdas_originales':len(original),'celdas_originales_ajustadas':sum(c.metadata.estudio_tipo=='original_ajuste_malla' for c in original),'celdas_ejecutadas':len(code),'paginas_pdf':len(pdf),'figuras':img})
(W/'VERIFICACION_ESTUDIO.json').write_text(json.dumps(stats,indent=2))
print(json.dumps(stats,indent=2))
