from pathlib import Path
from copy import deepcopy
import json
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT

path = Path('Lab2/resuelto/Mlearn_Lab2_PCA_MDA_report.docx')
qa = path.parent / '.qa'
backup = qa / 'report_original.docx'
if not backup.exists():
    backup.write_bytes(path.read_bytes())
doc = Document(backup)
metrics = json.loads((qa / 'metrics.json').read_text(encoding='utf8'))
blue = RGBColor.from_string('17538A')

answers = [
    [
        'Resultados: con 3 y 2 características, LC (LDA) y QC (QDA) no cometen errores en train ni en test. Al pasar a 1D, el error de test sube al 2,600 % con LC y al 2,267 % con QC.',
        'Scatter: en PCA 2D las tres nubes están bien separadas. En 1D, la clase 0 sigue separada, pero las clases 1 y 2 se solapan y concentran los errores.',
        'Explicación breve: dos componentes conservan el 96,208 % de la varianza y mantienen la separación. Una conserva el 83,461 %, pero pierde información discriminante. QC aprovecha las distintas dispersiones y obtiene algo menos de error en 1D.'
    ],
    [
        'Resultados: con 3 características y con MDA 2D, ambos clasificadores tienen error cero. Con MDA 1D, el error de test es 7,867 % para LC y 7,733 % para QC.',
        'Scatter: las clases se separan en el plano MDA 2D. En 1D, la clase 0 queda apartada, mientras que las clases 1 y 2 se solapan.',
        'Explicación breve: MDA utiliza las etiquetas y permite como máximo dos componentes con tres clases. En esta ejecución, conservar solo la primera dirección discriminante pierde la separación entre las clases 1 y 2; por eso MDA 1D resulta peor que PCA 1D. MDA no garantiza menor error para cualquier dimensión.'
    ],
    [
        'Resultados: al bajar la SNR a 0 dB aumenta el ruido. En 3D, el error de test es 13,200 % con LC y 6,267 % con QC. Tras PCA 2D sube al 19,867 % y 17,267 %; en 1D alcanza el 22,400 % y 21,000 %, respectivamente.',
        'Scatter: en 2D las nubes presentan mayor dispersión y solapamiento que a 10 dB. En 1D los intervalos de las tres clases se superponen, especialmente los de las clases 1 y 2.',
        'Explicación breve: PCA conserva varianza total, que también incluye ruido. Dos componentes retienen el 84,416 % y una el 64,231 %, pero se pierde información útil para clasificar. QC mejora el error de test frente a LC porque puede modelar una covarianza diferente por clase.'
    ],
    [
        'Resultados: MDA 2D mantiene el error de LC respecto a 3D (13,200 % en test). En QC, el error pasa del 6,267 % en 3D al 8,067 % en 2D, todavía inferior al 17,267 % de PCA 2D. MDA 1D empeora: 28,800 % con LC y 28,067 % con QC en test.',
        'Scatter: en MDA 2D las clases 1 y 2 se distinguen mejor que en PCA 2D, aunque queda solapamiento cerca del centro. En 1D se superponen fuertemente; la clase 0 también invade parte de sus intervalos.',
        'Explicación breve: las dos direcciones MDA conservan la información necesaria para la regla lineal, pero pueden perder información de covarianzas útil para QC. Una dirección es insuficiente. En estos resultados, dos componentes MDA ofrecen el mejor equilibrio al reducir dimensión; train y test son próximos y no sugieren sobreajuste fuerte.'
    ]
]

def add_after(anchor, text, bold=False):
    el = OxmlElement('w:p')
    anchor.addnext(el)
    p = Paragraph(el, doc._body)
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.08
    p.paragraph_format.keep_together = True
    p.paragraph_format.keep_with_next = bold
    r = p.add_run(text)
    r.bold = bold
    r.font.name = 'Calibri'
    r.font.size = Pt(10.5)
    r.font.color.rgb = blue
    return el

for idx, (snr, method) in enumerate(((10,'PCA'), (10,'MDA'), (0,'PCA'), (0,'MDA'))):
    table = doc.tables[idx]
    data = metrics[str(snr)]
    for row, classifier in ((2, 'lda_error'), (3, 'qda_error')):
        values = []
        for key in ('3D', f'{method}2', f'{method}1'):
            train, test = data[key][classifier]
            values.extend((test, train))
        for col, value in enumerate(values, start=1):
            cell = table.cell(row, col)
            cell.text = f'{100*value:.3f} %'.replace('.', ',')
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    r.font.name = 'Calibri'
                    r.font.size = Pt(10)
                    r.font.color.rgb = blue
    for row in table.rows:
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    # Keep a four-row results table on one page.
    for row in table.rows[:-1]:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.keep_with_next = True
    anchor = table._tbl
    for text, bold in [('Respuesta añadida', True), ('Errores expresados en porcentaje. LC = LDA; QC = QDA.', False)] + [(t, False) for t in answers[idx]]:
        anchor = add_after(anchor, text, bold)

# Explain the visual convention before the original first question.
q1 = next(p for p in doc.paragraphs if p.text.startswith('Q1:'))
note = q1.insert_paragraph_before()
r = note.add_run('Respuestas añadidas en azul; enunciados originales conservados en negro. Resultados con semilla 5, 1500 muestras de train y 1500 de test; proyecciones ajustadas solo con train.')
r.font.name = 'Calibri'
r.font.size = Pt(10)
r.font.color.rgb = blue
note.paragraph_format.space_after = Pt(8)

doc.save(path)
# Verify that all original question texts and the complete Q5+ XML are preserved.
old = Document(backup)
assert [p.text for p in old.paragraphs if p.text.startswith('Q')] == [p.text for p in doc.paragraphs if p.text.startswith('Q')]
def tail(d):
    body = list(d._element.body)
    start = next(i for i, e in enumerate(body) if ''.join(e.itertext()).startswith('Q5.'))
    return [e.xml for e in body[start:]]
assert tail(old) == tail(doc)
print('Report completed: Q1–Q4, 24 numeric results; Q5 onwards preserved exactly.')
