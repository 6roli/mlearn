from pathlib import Path
import nbformat,difflib
O=Path(__file__).resolve().parent.parent
R=O.parent
changes=[]
for part in [1,2]:
    original=nbformat.read(R/f'Mlearn_lab1_{part}.ipynb',as_version=4)
    nb=nbformat.read(O/f'Mlearn_lab1_{part}_ejecutado.ipynb',as_version=4)
    seen=set()
    for c in nb.cells:
        if c.cell_type!='code' or not c.metadata.get('lab_changed'): continue
        i=c.metadata.lab_original_cell
        key=(i,c.source)
        if key in seen: continue
        seen.add(key)
        diff='\n'.join(difflib.unified_diff(original.cells[i-1].source.splitlines(),c.source.splitlines(),fromfile=f'original celda {i}',tofile='copia resuelta',lineterm=''))
        changes.append(f'## Parte {part} celda original {i}\n\n```diff\n{diff}\n```')
(O/'CAMBIOS.md').write_text('''# Cambios de código

Se conservan los originales. Las copias ejecutadas incluyen todas las ejecuciones requeridas. CAMBIO identifica ediciones y AÑADIDO identifica bloques nuevos.

Parte 1: SNR 3, 0, -3, -10; semilla de barajado; means_ en las impresiones; media vectorial y solve/einsum en Mahalanobis; guardado de figuras y resumen.

Parte 2: SNR/ro por caso; sigma[0] *= 30 para Q12; semillas; clases y colores coherentes; fronteras multiclase reales; malla 300x300; scipy.linalg.eigvals y resultados por clase. La malla solo cambia el dibujo.

Q8 se interpreta como comparación de Q6 y Q7, siguiendo la guía; el Word contiene una referencia circular. Se usa la numeración Q1-Q12 del Word.

'''+ '\n\n'.join(changes),encoding='utf-8')
(O/'LEEME.md').write_text('''# Lab1 resuelto

- Lab1_parte1_ejecuciones.pdf: cuatro ejecuciones completas (SNR 3, 0, -3 y -10 dB). Código, resultados numéricos y 20 figuras. 42 páginas. Responde a Q2-Q5.
- Lab1_parte2_ejecuciones.pdf: cinco ejecuciones completas de QPSK, incluyendo sigma[0] multiplicada por 30. Código, resultados numéricos y 20 figuras. 42 páginas. Responde a Q6-Q12.
- Mlearn_lab1_report_resuelto.docx: copia del report original con las doce preguntas y sus respuestas en español. El campo de nombres queda para completarlo.
- Mlearn_lab1_1_ejecutado.ipynb y Mlearn_lab1_2_ejecutado.ipynb: notebooks con celdas ejecutadas y salidas guardadas. Seleccionar el kernel mlearn-lab0 para repetirlos.
- CAMBIOS.md: diferencias de código respecto a los notebooks originales. En los PDF, cada celda editada está marcada CAMBIO y cada bloque nuevo AÑADIDO.

Parte 1 evalúa sobre TEST independiente (2000 puntos). Parte 2 evalúa sobre TRAIN (4000 puntos), siguiendo el notebook suministrado. No confundir las dos medidas de error. Todas las ejecuciones utilizan semilla 5.

Q5 calcula la media de distancias de Mahalanobis cuadradas dirigidas. Se corrige la media escalar del original y se incluyen ambos cálculos para comparar. Q8 compara Q6 con Q7 siguiendo la guía. Q10 incorpora scipy.linalg.eigvals con SNR 10 dB.

La carpeta .work contiene los scripts, datos numéricos, figuras y materiales de verificación usados para generar los entregables. Los notebooks y el report originales se conservan fuera de resuelto_pdf.
''',encoding='utf-8')
print('Documentación UTF-8 actualizada')
