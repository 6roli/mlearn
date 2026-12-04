import sys, json, io, base64, textwrap, re, html
from pathlib import Path
WORK = Path(__file__).resolve().parent
OUT = WORK.parent
ROOT = OUT.parents[1]
sys.path.insert(0,str(WORK/'packages'))
import nbformat
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted, Image, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def load(tag): return json.loads((WORK/'resultados'/f'{tag}.json').read_text())
P1=[load(f'p1_snr_{s}') for s in [3,0,-3,-10]]
P2={key:load('p2_'+key) for key in ['rho0','rho05','caso3_5','caso3_10','sigma30']}
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFont(TTFont('Consolas','C:/Windows/Fonts/consola.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='ArialBold',italic='Arial',boldItalic='ArialBold')
styles=getSampleStyleSheet()
for key in ['Normal','BodyText']:
    styles[key].fontName='Arial'; styles[key].fontSize=10; styles[key].leading=14
for key in ['Title','Heading1','Heading2','Heading3']:
    styles[key].fontName='ArialBold'; styles[key].textColor=colors.black
styles['Code'].fontName='Consolas'
styles['Code'].fontSize=7.5
styles['Code'].leading=9.4
styles['Code'].spaceAfter=8
styles.add(ParagraphStyle('Output',fontName='Consolas',fontSize=8,leading=10,spaceAfter=8))
styles.add(ParagraphStyle('Change',fontName='ArialBold',fontSize=9,leading=12,textColor=colors.HexColor('#8A4900'),spaceBefore=8,spaceAfter=5))
styles.add(ParagraphStyle('CellLabel',fontName='ArialBold',fontSize=9,leading=12,spaceBefore=10,spaceAfter=5,keepWithNext=True))

def p(text, style='BodyText'): return Paragraph(html.escape(text),styles[style])
def pdf_table(rows,widths=None):
    data=[[p(str(x)) for x in row] for row in rows]
    t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E9EEF4')),('GRID',(0,0),(-1,-1),.5,colors.HexColor('#CCCCCC')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    return t
def footer(canvas,doc):
    canvas.saveState(); canvas.setFont('Arial',8); canvas.setFillColor(colors.HexColor('#666666'))
    canvas.drawString(43,24,'Lab 1 · Ejecuciones reales · Semilla 5')
    canvas.drawRightString(A4[0]-43,24,str(doc.page));canvas.restoreState()
def wrapped(text,width=100):
    return '\n'.join('\n'.join(textwrap.wrap(line,width,replace_whitespace=False,drop_whitespace=False,break_long_words=True,break_on_hyphens=False)) if line else '' for line in text.splitlines())

def make_pdf(part):
    nb=nbformat.read(OUT/f'Mlearn_lab1_{part}_ejecutado.ipynb',as_version=4)
    story=[p(f'Lab 1 Parte {part}','Title'),p('Código y salidas de las ejecuciones necesarias','Heading2')]
    story += [p('Cada bloque In [n] es una celda ejecutada. Debajo aparecen sus salidas numéricas y figuras reales. CAMBIO identifica una celda editada; AÑADIDO identifica código nuevo. Las celdas sin esas marcas conservan el código suministrado.'),Spacer(1,10)]
    if part==1:
        story += [p('Q2 a Q5 Test independiente','Heading2'),p('Cuatro ejecuciones completas con SNR 3, 0, -3 y -10 dB; 1000 muestras de entrenamiento y 1000 de test por clase. Se reinicia la generación con semilla 5 en cada caso.'),
                  pdf_table([['SNR dB','Error LDA','Error QDA','AUC LDA','AUC QDA']]+[[r['snr_db'],f"{r['lda_error']:.4f}",f"{r['qda_error']:.4f}",f"{r['lda_auc']:.6f}",f"{r['qda_auc']:.6f}"] for r in P1],[80,105,105,105,105]),
                  Spacer(1,12),p('Cambios realizados','Heading2'),p('Se usa -10 dB como pide el report. Se fija también la semilla del barajado. Se corrige la impresión de means_ y el cálculo de la media vectorial en Mahalanobis. solve y einsum calculan las mismas distancias sin crear una matriz de tamaño 1000×1000.'),
                  p('Q5 muestra distancias cuadradas medias dirigidas: no son la distancia simétrica entre centroides. Se calcula sobre el test siguiendo el notebook y se incluyen también los valores obtenidos por el código original con media escalar, claramente identificados. El promedio se puede multiplicar por 1000 para obtener la suma de la definición de las diapositivas.')]
    else:
        story += [p('Q6 a Q12 Casos QPSK','Heading2'),p('Cinco ejecuciones completas. Los errores de esta parte son sobre TRAIN, siguiendo el notebook original; no son una estimación independiente del error de generalización. Las etiquetas 0, 1, 2, 3 corresponden a las clases 1, 2, 3, 4 del report.'),
                  pdf_table([['Caso','SNR dB','Error LDA','Error QDA']]+[[k,r['snr_db'],f"{r['lda_error']:.5f}",f"{r['qda_error']:.5f}"] for k,r in P2.items()],[200,90,105,105]),
                  Spacer(1,12),p('Cambios realizados','Heading2'),p('SNR y ro se ajustan para cada pregunta. En Q12, sigma[0] se multiplica por 30 antes de construir M_covar. Se añade scipy.linalg.eigvals para Q10 y se guardan los resultados y figuras. Se corrigen las fronteras multiclase LDA y los colores. La malla de visualización pasa a 300×300 para evitar millones de puntos; no cambia el entrenamiento ni los errores.'),
                  p('Q8 contiene una referencia circular en el Word: se compara Q6 con Q7 siguiendo la guía. La guía numera de otra manera sus últimas preguntas; aquí se usa la numeración Q1 a Q12 del Word.')]
    story.append(PageBreak())
    count=0; figures=0; outputs=0
    for cell in nb.cells:
        if cell.cell_type=='markdown':
            if cell.source.startswith('## Ejecución '):
                if count: story.append(PageBreak())
                story.append(p(cell.source[3:],'Heading1'))
            elif cell.source.lstrip().startswith('#'):
                title=cell.source.splitlines()[0].lstrip('# ').replace('**','')
                if not title.startswith(('Lab 1 Parte','Machine Learning')):
                    story.append(p(title,'Heading2'))
            continue
        count+=1
        assert cell.execution_count is not None, 'Celda sin ejecutar'
        mark='CAMBIO' if cell.metadata.get('lab_changed') else ('AÑADIDO' if '# AÑADIDO' in cell.source else 'ORIGINAL')
        original=cell.metadata.get('lab_original_cell')
        story.append(p(f'In [{cell.execution_count}] · {mark}'+(f' · Celda original {original}' if original else ''),'Change' if mark!='ORIGINAL' else 'CellLabel'))
        story.append(Preformatted(wrapped(cell.source,100),styles['Code']))
        for output in cell.get('outputs',[]):
            assert output.output_type!='error', output
            if output.output_type=='stream':
                text=output.text
                # Retener avisos relevantes, eliminar solo secuencias de control de terminal.
                text=re.sub(r'\x1b\[[0-9;]*m','',text)
                if text.strip():
                    story.append(p('Salida','CellLabel'))
                    story.append(Preformatted(wrapped(text,96),styles['Output'])); outputs+=1
            if output.output_type in ('display_data','execute_result'):
                data=output.get('data',{})
                if 'image/png' in data:
                    raw=base64.b64decode(data['image/png'])
                    from PIL import Image as PILImage
                    im=PILImage.open(io.BytesIO(raw)); w,h=im.size
                    scale=min(500/w,610/h)
                    story.append(Image(io.BytesIO(raw),width=w*scale,height=h*scale)); story.append(Spacer(1,10)); figures+=1
                elif data.get('text/plain','').strip():
                    story.append(Preformatted(wrapped(data['text/plain'],96),styles['Output']));outputs+=1
    path=OUT/f'Lab1_parte{part}_ejecuciones.pdf'
    SimpleDocTemplate(str(path),pagesize=A4,leftMargin=43,rightMargin=43,topMargin=40,bottomMargin=42,title=f'Lab 1 Parte {part} Ejecuciones',author='').build(story,onFirstPage=footer,onLaterPages=footer)
    print(path.name,'celdas',count,'figuras',figures,'salidas',outputs,flush=True)
    return {'parte':part,'celdas_ejecutadas':count,'figuras':figures,'salidas_texto':outputs}

def para_after(anchor,text='',bold=False):
    new=OxmlElement('w:p'); anchor._p.addnext(new)
    from docx.text.paragraph import Paragraph as DocParagraph
    p=DocParagraph(new,anchor._parent)
    run=p.add_run(text);run.bold=bold
    p.paragraph_format.space_after=Pt(7)
    p.paragraph_format.keep_together=True
    return p

def math_after(anchor, text):
    p=para_after(anchor)
    om=OxmlElement('m:oMathPara');m=OxmlElement('m:oMath');r=OxmlElement('m:r');t=OxmlElement('m:t');t.text=text;r.append(t);m.append(r);om.append(m);p._p.append(om)
    return p

def make_docx():
    source=ROOT/'Lab1'/'Mlearn_lab1_report.docx'
    doc=Document(source)
    # Las curvas necesitan dos columnas amplias dentro de las seis pulgadas útiles.
    roc_table=doc.tables[2]
    roc_table.autofit=False
    for column,width in zip(roc_table.columns,[0.6,2.7,2.7]):
        column.width=Inches(width)
    for row in roc_table.rows:
        for cell,width in zip(row.cells,[0.6,2.7,2.7]):
            cell.width=Inches(width)
    anchors={}
    for para in doc.paragraphs:
        match=re.match(r'Q(\d+)[.:]',para.text)
        if match: anchors[int(match.group(1))]=para
    # Completar las tablas originales manteniendo su ubicación y encabezados.
    for row,name in [(1,'lda_error'),(2,'qda_error')]:
        for col,r in enumerate(P1,1): doc.tables[0].cell(row,col).text=f'{r[name]:.4f} ({100*r[name]:.2f} %)'
    for row,name in [(1,'lda_cm'),(2,'qda_cm')]:
        for col,snr in [(1,-3),(2,-10)]:
            matrix=next(r for r in P1 if r['snr_db']==snr)[name]
            doc.tables[1].cell(row,col).text='\n'.join('  '.join(f'{v:4d}' for v in line) for line in matrix)
    # Q4: la tabla original contiene cuatro huecos; se rellenan con las curvas correspondientes.
    from PIL import Image as PILImage
    for col,snr in [(1,-3),(2,-10)]:
        im=PILImage.open(WORK/'figuras'/f'p1_snr_{snr}_roc.png')
        w,h=im.size
        for row,model in [(1,'lda'),(2,'qda')]:
            crop=im.crop((0 if row==1 else w//2,40,w//2 if row==1 else w,h))
            dest=WORK/'figuras'/f'p1_snr_{snr}_roc_{model}.png';crop.save(dest)
            cell=doc.tables[2].cell(row,col);cell.text=''
            cell.paragraphs[0].add_run().add_picture(str(dest),width=Inches(2.45))
    for row,name in [(1,'lda_error'),(2,'qda_error')]:
        for col,key in [(1,'caso3_5'),(2,'caso3_10')]: doc.tables[3].cell(row,col).text=f"{P2[key][name]:.5f} ({100*P2[key][name]:.3f} %)"
    doc.tables[4].cell(0,0).text='SNR = 10 dB'
    e=P2['caso3_10']
    for k in range(4):
        for row,key in [(1,'theoretical_eigenvalues'),(2,'empirical_eigenvalues')]:
            doc.tables[4].cell(row,k+1).text='\n'.join(f'{v:.6f}' for v in e[key][k])

    cursor=doc.paragraphs[12]
    for text in [
        'Respuestas y resultados de las ejecuciones de Lab1',
        'Las respuestas se basan en los notebooks ejecutados incluidos en esta carpeta. LC corresponde a LDA y QC a QDA. Parte 1: métricas sobre test independiente. Parte 2: métricas sobre entrenamiento, como en el notebook original. Semilla de generación y barajado: 5. Se dejan los nombres en blanco para que los complete el alumno.',
        'Código modificado: véanse los bloques CAMBIO y AÑADIDO en los PDF y el archivo CAMBIOS.md. Se han añadido los autovalores de Q10 y los casos solicitados; se corrige la media por variable de Mahalanobis y la visualización de las fronteras multiclase LDA.']:
        cursor=para_after(cursor,text)
    def answer(q,texts):
        cursor=anchors[q]
        for text in texts: cursor=para_after(cursor,text)
        return cursor
    def img(cursor,name,width=5.9,caption=None):
        if caption:
            cursor=para_after(cursor,caption,bold=True)
            cursor.paragraph_format.keep_with_next=True
        cursor=para_after(cursor)
        cursor.add_run().add_picture(str(WORK/'figuras'/name),width=Inches(width))
        return cursor
    def table(cursor,headers,rows):
        t=doc.add_table(rows=1,cols=len(headers));t.style='Table Grid'
        for cell,text in zip(t.rows[0].cells,headers): cell.text=str(text)
        for row in rows:
            for cell,text in zip(t.add_row().cells,row): cell.text=str(text)
        cursor._p.addnext(t._tbl)
        # Una nueva línea ancla tras la tabla para conservar el orden de inserción.
        anchor=OxmlElement('w:p');t._tbl.addnext(anchor)
        from docx.text.paragraph import Paragraph as DocParagraph
        return DocParagraph(anchor,cursor._parent)

    cur=answer(1,['Para C = (σ²/2) [[1, ρ], [ρ, 1]], los autovalores son σ²(1 + ρ)/2 y σ²(1 − ρ)/2. Se obtienen anulando el determinante característico.'])
    cur=math_after(cur,'det(C − λI) = (σ²/2 − λ)² − (σ²ρ/2)² = 0')
    cur=math_after(cur,'λ₊ = (σ²/2)(1 + ρ)     λ₋ = (σ²/2)(1 − ρ)')
    para_after(cur,'Los autovectores asociados son (1, 1)/√2 y (1, −1)/√2. La matriz es semidefinida positiva si |ρ| ≤ 1 y definida positiva si σ² > 0 y |ρ| < 1. En el código, sigma[k] representa σ² de la clase k, no su desviación típica. Las longitudes de los semiejes de una elipse de igual densidad son proporcionales a la raíz cuadrada de los autovalores.')
    answer(2,['La tabla original se completa abajo con probabilidades empíricas de error en test (2000 muestras en cada ejecución). El error aumenta al reducir la SNR: LDA pasa de 0,95 % a 28,90 % y QDA de 1,00 % a 29,25 %. Con más ruido, las clases se solapan más.',
              'Ambas clases comparten la misma covarianza isotrópica; la regla MAP poblacional es lineal y LDA se ajusta al modelo generador. QDA estima dos covarianzas y no ofrece una ventaja sistemática aquí. Las diferencias de unas pocas muestras son compatibles con la variación muestral; se ha ejecutado una semilla, sin intervalos de confianza ni comparación estadística entre modelos.'])
    answer(3,['Filas: clase real 0 y 1. Columnas: clase predicha 0 y 1. Cada fila suma 1000. A −3 dB los dos modelos aciertan 1778 de 2000 muestras y cometen 222 errores. A −10 dB LDA comete 578 errores y QDA 585. El aumento de los elementos fuera de la diagonal muestra el mayor solapamiento al bajar la SNR. Los errores de las dos clases son de magnitud similar, coherente con priors iguales y medias simétricas.'])
    answer(4,['Las figuras en los huecos originales muestran las ROC de test, con clase positiva 1. A −3 dB: AUC LDA = 0,957424 y AUC QDA = 0,957379. A −10 dB: AUC LDA = 0,785035 y AUC QDA = 0,783575. Las curvas se acercan a la diagonal al disminuir la SNR; el poder de discriminación empeora. Los dos modelos tienen un comportamiento casi idéntico. El AUC resume todos los umbrales; el error de Q2 corresponde a la decisión por defecto del modelo.'])
    cur=answer(5,['Se sigue la cantidad calculada por el notebook: promedio, sobre las muestras de una clase, de su distancia de Mahalanobis CUADRADA respecto de la media y covarianza muestrales de la otra clase. Se estiman estos parámetros en el test siguiendo el código suministrado; este apartado es descriptivo y no interviene en el entrenamiento de los clasificadores. Se corrige np.mean(data) por np.mean(data, axis=0). No se toma raíz cuadrada.'])
    cur=math_after(cur,'D²(A → B) = (1/nA) Σx∈A (x − μB)ᵀ SB⁻¹ (x − μB)')
    cur=table(cur,['SNR dB','D² 0 → 1','D² 1 → 0','Referencia poblacional'],[[r['snr_db'],f"{r['md2_01']:.6f}",f"{r['md2_10']:.6f}",f"{r['theory_mean_md2']:.6f}"] for r in P1])
    cur=para_after(cur,'Las distancias disminuyen al bajar la SNR porque la separación entre clases, medida en unidades de ruido, se reduce. Con parámetros poblacionales compartidos, el promedio esperado vale d + ΔμᵀC⁻¹Δμ = 3 + 12·10^(SNRdB/10). El término 3 procede de la dispersión interna de la clase; no se trata solo de la distancia entre sus medias.')
    cur=para_after(cur,'El orden importa porque A → B usa SB y μB, mientras B → A usa SA y μA. Las covarianzas estimadas no coinciden exactamente aunque las poblacionales sí; por eso se obtienen valores distintos. La distancia de Mahalanobis entre dos centroides con UNA covarianza común sí sería simétrica. Las diapositivas escriben una suma; el notebook usa su promedio. Para la suma, multiplicar los resultados por 1000.')
    cur=para_after(cur,'Para contrastar con la ejecución literal del original, estos son sus resultados con la media escalar, antes de la corrección. No son los valores corregidos de la tabla anterior:')
    table(cur,['SNR dB','Original 0 → 1','Original 1 → 0'],[[r['snr_db'],f"{r['legacy_md2_01']:.6f}",f"{r['legacy_md2_10']:.6f}"] for r in P1])
    def case_answer(q,key,body):
        r=P2[key]
        cur=answer(q,[body,f"Errores TRAIN: LDA = {r['lda_error']:.5f} ({100*r['lda_error']:.3f} %); QDA = {r['qda_error']:.5f} ({100*r['qda_error']:.3f} %). Muestra: 4000 puntos, 1000 por clase. Filas de las matrices: clase real 1 a 4; columnas: clase predicha 1 a 4."])
        cur=table(cur,['Clase real','LDA predicciones 1 2 3 4','QDA predicciones 1 2 3 4'],[[k+1,'  '.join(str(v) for v in r['lda_cm'][k]),'  '.join(str(v) for v in r['qda_cm'][k])] for k in range(4)])
        cur=img(cur,f'p2_{key}_scatter.png',caption='Distribución de las muestras')
        cur=img(cur,f'p2_{key}_lda.png',caption='Regiones y fronteras LDA')
        cur=img(cur,f'p2_{key}_qda.png',caption='Regiones y fronteras QDA')
        return cur
    case_answer(6,'rho0','Se usa SNR = 10 dB y ρ = 0 en las cuatro clases. σ² = 0,05 y C = 0,025 I. Los autovalores son iguales y los grupos son aproximadamente circulares. LDA y QDA cometen respectivamente 9 y 8 errores. La diferencia de una muestra no demuestra superioridad: el modelo poblacional tiene covarianza común, por lo que sus fronteras óptimas son lineales. QDA introduce pequeñas diferencias por estimación independiente de las covarianzas.')
    case_answer(7,'rho05','Se usa SNR = 10 dB y ρ = 0,5 para todas las clases. C = [[0,025, 0,0125], [0,0125, 0,025]], con autovalores 0,0375 y 0,0125. Las nubes son elipses con eje mayor en la dirección (1, 1), y razón de semiejes √3. Los dos modelos clasifican correctamente las 4000 muestras de entrenamiento. El error empírico cero no implica que el error poblacional o en futuros datos sea cero.')
    answer(8,['El Word dice «Q8 y Q9», una referencia circular. Se interpreta como Q6 y Q7 porque así lo indica la guía. Se compara SNR = 10 dB y la misma cantidad de datos, cambiando ρ de 0 a 0,5.',
              'La traza de C permanece en 0,05, pero sus autovalores pasan de (0,025, 0,025) a (0,0125, 0,0375): el ruido se redistribuye entre direcciones y las nubes pasan de círculos a elipses. En esta realización, los errores bajan de 0,225 % / 0,200 % a 0 % / 0 % para LDA / QDA. Con covarianza común, LDA puede aprovechar la correlación mediante la distancia de Mahalanobis; QDA no necesita covarianzas distintas en la población. La mejora observada depende de la geometría de las medias respecto de las elipses y no significa que toda correlación reduzca siempre el error.'])
    answer(9,['Caso 3: ro = [0,5; 0; −0,5; 0,8]. Cada clase tiene una covarianza distinta. La tabla original se rellena con errores TRAIN. A 5 dB, LDA comete 251 errores y QDA 236; a 10 dB, LDA comete 6 y QDA 2. El aumento de SNR reduce el solapamiento. QDA dispone de una covarianza por clase, compatible con el generador de datos, y mejora el error observado. LDA impone una covarianza común y no representa todas las orientaciones. Los resultados son de entrenamiento y no bastan para cuantificar la ventaja en datos nuevos.'])
    cur=answer(10,['Se elige SNR = 10 dB para el caso 3 sin multiplicar sigma. La energía media es 0,5 y σ² = 0,5/10 = 0,05. Los autovalores teóricos se obtienen con Q1; los empíricos con scipy.linalg.eigvals(np.cov(X_train[y_train == k].T, ddof=1)). Se ordenan de menor a mayor en ambos casos. La tabla original se completa abajo. Las pequeñas diferencias se deben a la muestra finita de 1000 puntos por clase.'])
    cur=para_after(cur,'Código añadido para Q10',bold=True)
    for line in ["from scipy.linalg import eigvals", "for k in range(4):", "    cov_k = np.cov(X_train[y_train == k].T, ddof=1)", "    vals = np.sort(eigvals(cov_k).real)", "    print(k + 1, vals)"]:
        cur=para_after(cur,line);cur.runs[0].font.name='Consolas';cur.runs[0].font.size=Pt(9)
    cur=answer(11,['Las figuras siguientes corresponden al caso 3 y muestran las regiones predichas y las muestras. A 10 dB, los autovalores ordenados por clase son: clase 1 (0,0125; 0,0375), clase 2 (0,025; 0,025), clase 3 (0,0125; 0,0375) y clase 4 (0,005; 0,045). A 5 dB se multiplican todos por √10 ≈ 3,162278, porque la varianza es inversamente proporcional a la SNR lineal. Los semiejes aumentan por la raíz de ese factor.',
                   'ρ positivo orienta el eje mayor en (1, 1), ρ negativo en (1, −1). La clase 2 es circular; las clases 1 y 3 tienen razón de semiejes √3; la clase 4, con ρ = 0,8, tiene razón 3. Por eso la clase 4 es más alargada. Al bajar la SNR aumenta el tamaño de todas las nubes y su solapamiento. LDA dibuja fronteras rectas; QDA puede adaptarse a las orientaciones mediante fronteras curvas.'])
    for key in ['caso3_5','caso3_10']:
        for model in ['lda','qda']: cur=img(cur,f'p2_{key}_{model}.png',caption=f"SNR {P2[key]['snr_db']} dB {model.upper()}")
    cur=case_answer(12,'sigma30','Se usa SNR nominal = 10 dB y ro = [0,5; 0; −0,5; 0,8]. Se ejecuta sigma[0] *= 30 ANTES de construir M_covar. El nuevo sigma[0] es 1,5 (antes 0,05). En esta variable se guarda la varianza total, no la desviación típica. La covarianza de la clase 1 pasa a [[0,75, 0,375], [0,375, 0,75]], con autovalores 0,375 y 1,125. La matriz original de esa clase se ha multiplicado exactamente por 30.')
    para_after(cur,'La clase 1 se dispersa y se solapa con las otras tres, cuyas covarianzas permanecen iguales. LDA comete 508 errores (12,70 %) y QDA 195 (4,875 %): QDA reduce el error observado en 7,825 puntos porcentuales. En clase 1, LDA solo acierta 505/1000 y QDA 841/1000. Al estimar una covarianza común, LDA mezcla la gran dispersión de esta clase con las demás. QDA representa ambas escalas y crea regiones curvas más adecuadas. La SNR de 10 dB es la nominal previa al cambio: la SNR efectiva de clase 1 se reduce a 10 − 10·log10(30) ≈ −4,77 dB. El resto conserva su SNR. Se comparan errores de entrenamiento, sin afirmar que sean errores en test.')
    # Mantener el estilo del original y evitar huecos de respuesta vacíos.
    for para in list(doc.paragraphs):
        if not para.text.strip() and not para._p.xpath('.//w:drawing | .//m:oMath | .//m:oMathPara | .//w:br'):
            para._element.getparent().remove(para._element)
    for style in ['Normal','Title','Heading 1','Heading 2','Heading 3']:
        if style in doc.styles:
            doc.styles[style].font.color.rgb=RGBColor(0,0,0)
    for t in doc.tables:
        for row_i,row in enumerate(t.rows):
            for cell in row.cells:
                tcPr=cell._tc.get_or_add_tcPr()
                borders=OxmlElement('w:tcBorders')
                for side in ['top','left','bottom','right','insideH','insideV']:
                    e=OxmlElement('w:'+side);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
                tcPr.append(borders)
                for para in cell.paragraphs:
                    para.paragraph_format.space_after=Pt(4)
                    for run in para.runs:
                        run.font.size=Pt(10)
                        if row_i==0: run.bold=True
                if row_i==0:
                    shd=OxmlElement('w:shd');shd.set(qn('w:fill'),'E9EEF4');tcPr.append(shd)
            pr=row._tr.get_or_add_trPr()
            cant=OxmlElement('w:cantSplit');pr.append(cant)
            if row_i==0: pr.append(OxmlElement('w:tblHeader'))
    # Los párrafos de las preguntas permanecen exactamente como en el original.
    for para in anchors.values():
        para.paragraph_format.keep_with_next=True
    target=OUT/'Mlearn_lab1_report_resuelto.docx'
    doc.save(target)
    print('Word guardado',target.name,flush=True)

if __name__=='__main__':
    stats=[make_pdf(1),make_pdf(2)]
    make_docx()
    (WORK/'verificacion_contenido.json').write_text(json.dumps(stats,indent=2))
