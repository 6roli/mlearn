"""Preserve the supplied Word template and add reviewed answers with OOXML."""
from pathlib import Path
from copy import deepcopy
import json, zipfile, re
import xml.etree.ElementTree as E
from PIL import Image

ROOT=Path('Lab2/resuelto'); QA=ROOT/'.qa/completion'; path=ROOT/'Mlearn_Lab2_PCA_MDA_report.docx'
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'; R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
for pre,uri in [('w',W),('r',R),('wp','http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'),('a','http://schemas.openxmlformats.org/drawingml/2006/main'),('pic','http://schemas.openxmlformats.org/drawingml/2006/picture')]: E.register_namespace(pre,uri)
def tag(s): return '{'+W+'}'+s
def sub(p,t,**attrs): return E.SubElement(p,tag(t),{tag(k):str(v) for k,v in attrs.items()})
def text(p): return ''.join(t.text or '' for t in p.iter(tag('t')))
with zipfile.ZipFile(path) as z: files={n:z.read(n) for n in z.namelist()}
backup=QA/'report_antes_revision.docx'
if not backup.exists(): backup.write_bytes(path.read_bytes())
doc=E.fromstring(files['word/document.xml']); body=doc.find(tag('body'))
with zipfile.ZipFile('Lab2/Mlearn_Lab2_PCA_MDA_report.docx') as z: original=E.fromstring(z.read('word/document.xml'))
paras=list(original.iter(tag('p')))
m=json.loads((QA/'metrics.json').read_text(encoding='utf8'))
green='008000'; red='C00000'; black='000000'
def para(s,color=green,bold=False,size=21,keep=False):
    p=E.Element(tag('p')); pp=sub(p,'pPr'); sub(pp,'spacing',before=60,after=80,line=250,lineRule='auto')
    if keep: sub(pp,'keepNext')
    r=sub(p,'r'); rp=sub(r,'rPr'); sub(rp,'rFonts',ascii='Calibri',hAnsi='Calibri'); sub(rp,'sz',val=size); sub(rp,'color',val=color)
    if bold: sub(rp,'b')
    t=sub(r,'t'); t.text=s
    return p
def table(headers,rows,widths=None,color=green):
    t=E.Element(tag('tbl')); pr=sub(t,'tblPr'); sub(pr,'tblW',w=8640,type='dxa')
    borders=sub(pr,'tblBorders')
    for side in ['top','left','bottom','right','insideH','insideV']: sub(borders,side,val='single',sz=4,color='D9D9D9')
    widths=widths or [8640//len(headers)]*len(headers)
    grid=sub(t,'tblGrid')
    for width in widths: sub(grid,'gridCol',w=width)
    for i,row in enumerate([headers]+rows):
        tr=sub(t,'tr'); trp=sub(tr,'trPr'); sub(trp,'cantSplit')
        if i==0: sub(trp,'tblHeader')
        for value,width in zip(row,widths):
            tc=sub(tr,'tc'); tcp=sub(tc,'tcPr'); sub(tcp,'tcW',w=width,type='dxa'); sub(tcp,'vAlign',val='center')
            margins=sub(tcp,'tcMar')
            for side in ['top','bottom','left','right']: sub(margins,side,w=80,type='dxa')
            if i==0: sub(tcp,'shd',fill='EDEDED')
            p=para(str(value),black if i==0 else color,bold=i==0,size=19)
            sub(p.find(tag('pPr')),'jc',val='center'); tc.append(p)
    return t
rels=E.fromstring(files['word/_rels/document.xml.rels']); ct=E.fromstring(files['[Content_Types].xml']); imageid=100
if not any(e.get('Extension')=='png' for e in ct): E.SubElement(ct,'{http://schemas.openxmlformats.org/package/2006/content-types}Default',Extension='png',ContentType='image/png')
def image(name,width=5.85):
    global imageid
    imageid+=1; rid=f'rId{imageid}'; target=f'media/revision_{name}'; files['word/'+target]=(QA/name).read_bytes()
    E.SubElement(rels,'{http://schemas.openxmlformats.org/package/2006/relationships}Relationship',Id=rid,Type=R+'/image',Target=target)
    iw,ih=Image.open(QA/name).size; cx=int(width*914400); cy=int(cx*ih/iw)
    wp='http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'; a='http://schemas.openxmlformats.org/drawingml/2006/main'; pic='http://schemas.openxmlformats.org/drawingml/2006/picture'
    p=para(''); pp=p.find(tag('pPr')); sub(pp,'jc',val='center'); r=sub(p,'r'); draw=sub(r,'drawing')
    inline=E.SubElement(draw,'{'+wp+'}inline',distT='0',distB='0',distL='0',distR='0')
    E.SubElement(inline,'{'+wp+'}extent',cx=str(cx),cy=str(cy)); E.SubElement(inline,'{'+wp+'}docPr',id=str(imageid),name=name,descr=name)
    graphic=E.SubElement(inline,'{'+a+'}graphic'); data=E.SubElement(graphic,'{'+a+'}graphicData',uri=pic)
    pice=E.SubElement(data,'{'+pic+'}pic'); nv=E.SubElement(pice,'{'+pic+'}nvPicPr'); E.SubElement(nv,'{'+pic+'}cNvPr',id='0',name=name); E.SubElement(nv,'{'+pic+'}cNvPicPr')
    fill=E.SubElement(pice,'{'+pic+'}blipFill'); E.SubElement(fill,'{'+a+'}blip',{'{'+R+'}embed':rid}); stretch=E.SubElement(fill,'{'+a+'}stretch'); E.SubElement(stretch,'{'+a+'}fillRect')
    sp=E.SubElement(pice,'{'+pic+'}spPr'); xf=E.SubElement(sp,'{'+a+'}xfrm'); E.SubElement(xf,'{'+a+'}off',x='0',y='0'); E.SubElement(xf,'{'+a+'}ext',cx=str(cx),cy=str(cy)); geom=E.SubElement(sp,'{'+a+'}prstGeom',prst='rect'); E.SubElement(geom,'{'+a+'}avLst')
    return p
def pct(v): return f'{100*v:.3f} %'.replace('.',',')
def errors(data): return table(['Clasificador','Error train','Error test'],[[cl,pct(data[cl]['train']),pct(data[cl]['test'])] for cl in ['LC','QC']])
def matrix(data,cl,color=green):
    return table(['Real / predicha']+m['classes'],[[m['classes'][i]]+row for i,row in enumerate(data[cl]['matrix'])],widths=[2140]+[1300]*5,color=color)
def quote(s,wrong=True): return para('Tu respuesta: '+s,red if wrong else black)
sections={}
sections[5]=[para('Cada curva fina es una muestra de un fonema; la curva negra indica su media. El panel inferior derecho compara las medias de las cinco clases. Las 256 features son valores de log-potencia en frecuencias entre 0 y aproximadamente 8 kHz. Se mantiene la etiqueta «dc» usada en el notebook.'),image('spectra.png',5.5),para('Una separación entre medias sugiere frecuencias útiles, pero la dispersión y el solapamiento de las muestras también determinan la capacidad de clasificación.')]
sections[6]=[quote(text(paras[137]),False),quote(text(paras[138])),para('Corrección: el comentario sobre LDA es razonable, pero las cifras que habías pegado corresponden a las primeras 64 features. Q6 pide las 256. En QDA, con todas las features el sobreajuste es fuerte: el error de training es casi cero y el de test es aproximadamente 17 %.'),para('Resultados que habías incluido, correspondientes a 64 features:',red,bold=True),errors(m['first64']),para('Resultados correctos para Q6: las 256 features.',bold=True),errors(m['all']),para('LDA estima una covarianza compartida; QDA estima una por clase. Con 256 variables hay 32 896 parámetros de covarianza por clase para QDA, lo que aumenta la variabilidad de la estimación. LDA generaliza mejor en esta partición. El principal problema de QDA no es su error de training, sino la gran diferencia con el de test.')]
# Mark the misplaced 64-feature results red without changing their numbers.
for e in sections[6][4].iter(tag('color')): e.set(tag('val'),red)
sections[7]=[quote(text(paras[171])),para('Corrección: las filas representan las cinco clases reales y las columnas las clases predichas; no representan features. La diagonal cuenta aciertos y el resto, confusiones. Orden: aa, ao, dc, iy, sh. Las filas suman 208, 307, 227, 349 y 262 muestras; total de test: 1353.'),para('Matrices que habías pegado en Q6 (64 features):',red,bold=True),para('LC con 64 features',red,bold=True),matrix(m['first64'],'LC',red),para('QC con 64 features',red,bold=True),matrix(m['first64'],'QC',red),para('Matrices correctas para Q7 (256 features):',bold=True),para('LC (LDA)',bold=True),matrix(m['all'],'LC'),para('QC (QDA)',bold=True),matrix(m['all'],'QC'),para('Con LC, aa y ao concentran 92 de los 99 errores. Con QC, 163 muestras aa se predicen como ao y 55 muestras dc como iy. Hay 230 errores en total. QC mejora el ajuste de training, pero empeora claramente la generalización; las covarianzas estimadas con tantas variables son menos estables.')]
sections[8]=[quote(text(paras[175]),False),quote(text(paras[176]),False),quote(text(paras[178])),para('Corrección: mantenemos los índices [10, 25] (contando desde cero), aproximadamente 0,3125 y 0,78125 kHz según el eje del notebook. Son una elección manual exploratoria, no una pareja demostrada como óptima. La separación de las medias no basta: hay que considerar también la dispersión de cada clase. Para elegir una pareja por su error se debe usar validación dentro de training, sin optimizar sobre test.'),errors(m['manual']),para('Con dos features, los errores de test son 28,086 % (LC) y 27,642 % (QC), mayores que con 256 features: 7,317 % y 16,999 %. También empeoran frente a 64 features: 7,982 % y 11,234 %. La proximidad entre training y test indica que aquí domina la falta de información discriminante, sin una brecha grande de sobreajuste.')]
sections[9]=[image('boundaries.png'),para('Se muestran las muestras de test y las regiones predichas por modelos ajustados solo con training. LC genera fronteras lineales entre clases; QC permite fronteras cuadráticas. Con las features 10 y 25 las clases se solapan, especialmente aa y ao, por lo que una frontera más flexible solo mejora ligeramente el error.'),para('En la celda del notebook que dibuja rectas a partir de cada coeficiente de LDA, las rectas corresponden a puntuaciones de clase iguales a cero. La frontera real entre dos clases se obtiene igualando sus puntuaciones. Las regiones calculadas con predict, como en esta figura, muestran directamente la clasificación efectiva.')]
sections[10]=[para('PCA se ajusta exclusivamente con las 3156 muestras de training; las 1353 de test se proyectan con la misma transformación. Se evalúan las 256 dimensiones posibles con la partición estratificada y random_state=5. Las líneas continuas muestran training y las discontinuas, test.'),image('pca_curves.png'),para('PCA ordena componentes por varianza, no por capacidad de distinguir fonemas. Con muy pocas componentes se pierde información útil; con muchas, especialmente para QC, puede aumentar la diferencia entre training y test.')]
best={cl:min(m['pca'],key=lambda row:row[cl]['test']) for cl in ['LC','QC']}
sections[11]=[table(['Modelo','d con mínimo test observado','Train','Test'],[[cl,best[cl]['d'],pct(best[cl][cl]['train']),pct(best[cl][cl]['test'])] for cl in ['LC','QC']],widths=[1300,3300,2000,2000]),para('Estos son los mínimos observados en esta partición, no una selección independiente del modelo. Para fijar la dimensión se debe utilizar validación cruzada dentro de training y evaluar una única vez en un test reservado. QC necesita controlar más la dimensión porque estima una covarianza por clase; la caída del error de training por sí sola no justifica conservar más componentes.'),para('Para LC conviene retener suficientes componentes para conservar la información discriminante. Para QC conviene una dimensión que combine error de validación bajo y una diferencia moderada entre training y validación; conservar las 256 features produce una brecha de sobreajuste muy grande.')]
sections[12]=[para('Con cinco clases y 256 variables, MDA admite dmax = min(256, 5 − 1) = 4 componentes discriminantes. La reducción MDA se ajusta con training y las etiquetas de training; después se entrenan LC y QC en el espacio proyectado.'),image('mda_curves.png'),table(['d','LC train','LC test','QC train','QC test'],[[row['d'],pct(row['LC']['train']),pct(row['LC']['test']),pct(row['QC']['train']),pct(row['QC']['test'])] for row in m['mda']])]
rows=[]
for d in range(1,5):
    for method in ['pca','mda']:
        r=m[method][d-1]; rows.append([method.upper(),d,pct(r['LC']['train']),pct(r['LC']['test']),pct(r['QC']['train']),pct(r['QC']['test'])])
sections[13]=[table(['Método','d','LC train','LC test','QC train','QC test'],rows,widths=[1440]*6),para('PCA busca direcciones de varianza total máxima sin usar las etiquetas. MDA utiliza las clases y busca direcciones con separación entre medias grande respecto a la dispersión interna. Por eso pueden dar errores muy diferentes con el mismo número de componentes; la comparación anterior usa las mismas muestras y la misma partición.'),para('Con las cuatro componentes MDA, LC conserva el espacio discriminante necesario para su regla de decisión y reproduce el resultado de LC con las 256 variables, salvo diferencias numéricas. Para QC esa equivalencia no está garantizada: la separación también depende de diferencias entre covarianzas, que MDA puede descartar.'),para('Las dimensiones pequeñas reducen el número de parámetros de QC y pueden mejorar su generalización. Una sola componente puede ser insuficiente para separar cinco fonemas. La elección entre PCA y MDA y de su dimensión debe basarse en validación dentro de training, no en buscar repetidamente el menor error del test.')]
# Keep the established Q1-Q4 text, tables and original question formatting.
note=next(p for p in body if text(p).startswith('Respuestas añadidas en azul'))
index=list(body).index(note); body.remove(note)
body.insert(index,para('Criterio de revisión: respuestas previas correctas conservadas; errores y resultados mal ubicados en rojo; correcciones y respuestas completadas en verde. Las respuestas ya añadidas a Q1–Q4 permanecen en azul. LC = LDA; QC = QDA.',black,size=20))
questions={int(re.match(r'Q(\d+)',text(p)).group(1)):p for p in body if re.match(r'Q\d+',text(p))}
# Remove empty answer slots after Q5 and repopulate in the existing order.
for q in range(5,14):
    anchor=questions[q]; start=list(body).index(anchor)+1
    end=list(body).index(questions[q+1]) if q<13 else list(body).index(body.find(tag('sectPr')))
    for item in list(body)[start:end]: body.remove(item)
    pp=anchor.find(tag('pPr'))
    if pp is None: pp=E.Element(tag('pPr')); anchor.insert(0,pp)
    if pp.find(tag('keepNext')) is None: sub(pp,'keepNext')
    # Each substantive answer starts cleanly, keeping the original template typography.
    if pp.find(tag('pageBreakBefore')) is None: sub(pp,'pageBreakBefore')
    for offset,item in enumerate(sections[q]): body.insert(start+offset,item)
files['word/document.xml']=E.tostring(doc,encoding='utf-8',xml_declaration=True)
files['word/_rels/document.xml.rels']=E.tostring(rels,encoding='utf-8',xml_declaration=True)
files['[Content_Types].xml']=E.tostring(ct,encoding='utf-8',xml_declaration=True)
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
    for name,data in files.items(): z.writestr(name,data)
assert len(questions)==13
for s in [text(paras[i]) for i in [137,138,171,175,176,178]]: assert s in text(doc)
print('Saved',path,'with all 13 questions and all original prose answers.')
print('PCA minima:',{cl:(r['d'],r[cl]['train'],r[cl]['test']) for cl,r in best.items()})
