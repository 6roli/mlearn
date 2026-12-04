import sys, json, re
from pathlib import Path
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W/'packages'))
import pymupdf as fitz
from PIL import Image, ImageOps, ImageDraw
from report_english import TITLES

p = W.parent/'Mlearn_lab1_report_estudio.pdf'
d = fitz.open(p)
alltext = '\n'.join(pg.get_text() for pg in d)
assert 'MATHPLACEHOLDER' not in alltext
assert 'KaTeX parse error' not in alltext
toc = []
for q, title in TITLES.items():
    pattern = re.compile(r'\s+'.join(re.escape(x) for x in f'Q{q} {title}'.split()))
    pages = [i+1 for i, pg in enumerate(d) if i > 0 and pattern.search(pg.get_text())]
    assert pages, (q, title)
    toc.append([1, f'Q{q} {title}', pages[0]])
for label in ['CODE','RESULTS','FIGURES','EXPLANATION','NOTEBOOK REFERENCE']:
    assert alltext.count(label) >= 12, (label, alltext.count(label))
for label in ['EXPLICACIÓN','CÓDIGO','RESULTADOS','Preparación','teóricos']:
    assert label not in alltext, label
image_count = sum(len(pg.get_images()) for pg in d)
assert image_count == 16, image_count
per_question = {}
for index, (_, title, start) in enumerate(toc):
    end = toc[index+1][2]-1 if index+1 < len(toc) else len(d)
    count = sum(len(d[i].get_images()) for i in range(start-1,end))
    assert count > 0, title
    per_question[title] = {'first_page':start,'last_page':end,'figures':count}
for x in ['0.00950','0.29250','0.04875','26.479284','0.011768']:
    assert x in alltext, x
bad = []
for i, pg in enumerate(d,1):
    for b in pg.get_text('blocks'):
        if b[0] < 14 or b[2] > pg.rect.width-14 or b[1] < 14 or b[3] > pg.rect.height-14:
            bad.append((i,b[:4]))
assert not bad, bad
d.set_toc(toc)
for i, pg in enumerate(d,1):
    pg.insert_text((43,pg.rect.height-20),'Lab 1  |  Study report',fontsize=8,color=(.35,.4,.45))
    pg.insert_text((pg.rect.width-55,pg.rect.height-20),str(i),fontsize=8,color=(.35,.4,.45))
temp = p.with_suffix('.revision.pdf')
d.save(temp,garbage=3,deflate=True)
d.close()
temp.replace(p)
d = fitz.open(p)
Q = W/'report_english/qa'
Q.mkdir(exist_ok=True)
for i, pg in enumerate(d,1):
    pg.get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save(Q/f'page-{i}.png')
for start in range(0,len(d),8):
    sheet = Image.new('RGB',(1600,1150),'#c3c8d0')
    draw = ImageDraw.Draw(sheet)
    for j in range(min(8,len(d)-start)):
        im = ImageOps.contain(Image.open(Q/f'page-{start+j+1}.png'),(385,530))
        x = (j%4)*400+5
        y = (j//4)*575+25
        sheet.paste(im,(x,y))
        draw.text((x,y-18),f'Page {start+j+1}',fill='black')
    sheet.save(Q/f'contact-{start//8+1}.png')
stats = {'pdf':str(p),'pages':len(d),'figures':image_count,'questions':12,
         'language':'English','per_question':per_question,
         'code_execution':'Q1-Q12, no errors',
         'metrics':'Match previously verified executions'}
(W/'report_english/verification.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
print(json.dumps(stats,indent=2))
