import sys, os, re, html, json, base64, subprocess, tempfile
from pathlib import Path
import nbformat, mistune
from pygments import highlight
from pygments.lexers import PythonLexer
from pygments.formatters import HtmlFormatter

W=Path(__file__).resolve().parent
O=W.parent
K=W/'katex/package/dist'
md=mistune.create_markdown(escape=False,plugins=['table','strikethrough','url'])

def markdown(source):
    # Normalizar únicamente la visualización de los títulos antiguos sin espacio.
    source=re.sub(r'(?m)^(#{1,6})(?=[^\s#])',r'\1 ',source)
    source=re.sub(r'\\begin\{split\}(.*?)\\end\{split\}',
        lambda m:'$$\\begin{aligned}'+m.group(1)+'\\end{aligned}$$',source,flags=re.S)
    maths=[]
    def math(match,display):
        expr=match.group(1)
        token=f'MATHPLACEHOLDER{len(maths)}END'
        tag='div' if display else 'span'
        maths.append((token,f'<{tag} class="formula {"display" if display else "inline"}" data-math="{html.escape(expr,quote=True)}"></{tag}>',display))
        return '\n\n'+token+'\n\n' if display else token
    source=re.sub(r'\$\$(.*?)\$\$',lambda m:math(m,True),source,flags=re.S)
    source=re.sub(r'(?<!\\)\$([^$\n]+?)\$',lambda m:math(m,False),source)
    rendered=md(source)
    for token,markup,display in maths:
        if display: rendered=rendered.replace('<p>'+token+'</p>',markup)
        rendered=rendered.replace(token,markup)
    return rendered

CSS='''
@page { size:A4; margin:15mm 15mm 17mm; }
* { box-sizing:border-box; }
body { font-family:Arial,sans-serif; color:#202124; font-size:12.5pt; line-height:1.48; margin:0; }
h1,h2,h3,h4 { color:#111; line-height:1.2; break-after:avoid; }
h1 { font-size:23pt; margin:1.1em 0 .55em; }
h2 { font-size:18pt; margin:1.1em 0 .55em; }
h3 { font-size:15pt; margin:1em 0 .45em; }
h4 { font-size:13pt; margin:1em 0 .45em; }
p { margin:.45em 0 .8em; orphans:3; widows:3; }
a { color:#195891; text-decoration:none; overflow-wrap:anywhere; }
li { margin:.25em 0; }
pre,code { font-family:Consolas,'Courier New',monospace; }
pre { font-size:9.5pt; line-height:1.38; white-space:pre-wrap; overflow-wrap:anywhere; margin:.4em 0 1em; tab-size:4; }
code { font-size:.9em; }
pre code { font-size:inherit; }
.input { padding:8px 10px; background:#f5f6f7; border:1px solid #dfe1e4; }
.output pre { font-size:10.5pt; background:white; padding:5px 0; }
.output img { display:block; max-width:100%; max-height:225mm; width:auto; height:auto; margin:12px auto 18px; break-inside:avoid; object-fit:contain; }
.label { font-size:9.5pt; color:#656b73; margin:12px 0 4px; break-after:avoid; }
.added .label,.adjusted .label { color:#14558d; font-weight:bold; }
.added.markdown { color:#164d77; margin:1em 0; padding:7px 0; border-top:1.5px solid #7cabc9; border-bottom:1px solid #b7cddd; }
.added.markdown h3 { color:#14558d; font-size:12pt; margin:0 0 .55em; }
.added .input { background:#f0f6fb; border-color:#a9c7de; }
.appendix { break-before:page; }
table { border-collapse:collapse; max-width:100%; margin:12px 0; font-size:10.5pt; }
th,td { border:1px solid #ccd1d8; padding:5px 8px; text-align:left; }
th { background:#edf0f4; }
thead { display:table-header-group; }
tr { break-inside:avoid; }
blockquote { margin-left:12px; color:#444; }
.formula.display { text-align:center; margin:18px 0; font-size:.9em; break-inside:avoid; }
.formula.inline { white-space:nowrap; }
hr { border:0; border-top:1px solid #ddd; margin:20px 0; }
'''

def render(part, notebook_path=None, pdf_path=None):
    nb=nbformat.read(notebook_path or O/f'Mlearn_lab1_{part}_ejecutado.ipynb',as_version=4)
    parts=[]
    for cell_index,cell in enumerate(nb.cells,1):
        kind=cell.metadata.get('estudio_tipo','')
        added=kind in ['nota_anadida','codigo_anadido']
        cls='added' if added else ('adjusted' if kind=='original_ajuste_malla' else 'original')
        if cell.cell_type=='markdown':
            extra=' appendix' if 'APÉNDICE AÑADIDO' in cell.source else ''
            parts.append(f'<section class="markdown {cls}{extra}">'+markdown(cell.source)+'</section>')
            continue
        count=cell.execution_count
        index=cell.metadata.get('estudio_celda_original',cell_index)
        label=f'In [{count}] · '+('CÓDIGO AÑADIDO POR CODEX' if added else f'Código original · celda {index}')
        if kind=='original_ajuste_malla':label+=' · AJUSTE DE MALLA SEÑALADO'
        parts.append(f'<section class="codecell {cls}"><div class="label">{html.escape(label)}</div><div class="input">'+highlight(cell.source,PythonLexer(),HtmlFormatter(nowrap=False))+'</div><div class="output">')
        for output in cell.get('outputs',[]):
            assert output.output_type!='error',output
            if output.output_type=='stream':
                text=re.sub(r'\x1b\[[0-9;]*m','',output.text)
                parts.append('<pre>'+html.escape(text)+'</pre>')
            elif output.output_type in ['display_data','execute_result']:
                data=output.get('data',{})
                if 'image/png' in data:
                    parts.append('<img alt="Salida gráfica de la celda ejecutada" src="data:image/png;base64,'+data['image/png']+'">')
                elif 'text/html' in data: parts.append(data['text/html'])
                elif 'text/plain' in data: parts.append('<pre>'+html.escape(data['text/plain'])+'</pre>')
        parts.append('</div></section>')
    doc='''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Lab 1 Parte '''+str(part)+''' con contexto original</title>
<link rel="stylesheet" href="'''+(K/'katex.min.css').as_uri()+'''">
<style>'''+CSS+HtmlFormatter(style='friendly').get_style_defs('.highlight')+'''</style>
<script src="'''+(K/'katex.min.js').as_uri()+'''"></script></head><body>'''+''.join(parts)+'''
<script>
document.querySelectorAll('[data-math]').forEach(el=>{
  katex.render(el.dataset.math,el,{displayMode:el.classList.contains('display'),throwOnError:false,strict:'ignore'});
});
document.fonts.ready.then(()=>{
 document.querySelectorAll('.formula.display > .katex-display > .katex').forEach(el=>{
   const width=el.getBoundingClientRect().width;
   const available=el.parentElement.parentElement.clientWidth;
   if(width>available) el.style.fontSize=(100*available/width)+'%';
 });
 document.body.dataset.ready='true';
});
</script></body></html>'''
    target=W/(f'original_parte{part}.html' if notebook_path else f'estudio_parte{part}.html')
    target.write_text(doc,encoding='utf-8')
    pdf=Path(pdf_path) if pdf_path else O/f'Lab1_parte{part}_estudio.pdf'
    profile=tempfile.mkdtemp(prefix=f'lab1_pdf_chrome_{part}_')
    chrome='C:/Program Files/Google/Chrome/Application/chrome.exe'
    args=[chrome,'--headless','--disable-gpu','--no-first-run','--no-default-browser-check',
          '--allow-file-access-from-files','--no-pdf-header-footer','--virtual-time-budget=5000',
          '--run-all-compositor-stages-before-draw','--user-data-dir='+profile,
          '--print-to-pdf='+str(pdf),target.as_uri()]
    result=subprocess.run(args,capture_output=True,text=True,timeout=150)
    assert result.returncode==0,result.stderr[-2000:]
    assert pdf.exists() and pdf.stat().st_size>100000
    print('PDF con todo el contexto:',pdf.name,pdf.stat().st_size,flush=True)

if __name__=='__main__':
    render(1)
    render(2)
