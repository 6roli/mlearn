from pathlib import Path
import zipfile,re
p=Path('Lab2/resuelto/Mlearn_Lab2_PCA_MDA_report.docx')
with zipfile.ZipFile(p) as z: f={n:z.read(n) for n in z.namelist()}
with zipfile.ZipFile('Lab2/resuelto/.qa/completion/report_antes_revision.docx') as z: old=z.read('word/document.xml').decode()
s=f['word/document.xml'].decode()
root=s[s.index('<w:document'):s.index('<w:body>')]
ns=re.findall(r'xmlns:([^= ]+)="([^"]+)"',old[:old.index('<w:body>')])
missing=''.join(' xmlns:'+k+'="'+v+'"' for k,v in ns if 'xmlns:'+k+'=' not in root)
s=s.replace('<w:document','<w:document'+missing,1)
f['word/document.xml']=s.encode()
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in f.items(): z.writestr(n,b)
print('Restored namespace declarations')
