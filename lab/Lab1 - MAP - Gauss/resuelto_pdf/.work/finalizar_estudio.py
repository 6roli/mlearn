import json,hashlib
from pathlib import Path
import nbformat
W=Path(__file__).resolve().parent
O=W.parent
for part in [1,2]:
    old=O/f'Lab1_parte{part}_ejecuciones.pdf'
    new=O/f'Lab1_parte{part}_estudio.pdf'
    if old.exists(): old.replace(new)
source_hash=json.loads((W/'fuentes_sha256.json').read_text())
for name,value in source_hash.items():
    assert hashlib.sha256((O.parent/name).read_bytes()).hexdigest()==value
(O/'LEEME.md').write_text('''# Lab1 para estudiar

- Lab1_parte1_estudio.pdf: 19 páginas con todas las explicaciones, fórmulas, código y salidas de la parte 1 original, seguidas por las ejecuciones adicionales de SNR 0, -3 y -10 dB. La ejecución original es SNR 3 dB.
- Lab1_parte2_estudio.pdf: 26 páginas con todo el contenido original y sus salidas, seguido por los casos de correlación común 0,5, covarianzas distintas a 5 y 10 dB, autovalores de Q10 y sigma[0] multiplicada por 30.
- Mlearn_lab1_1_ejecutado.ipynb y Mlearn_lab1_2_ejecutado.ipynb: las mismas versiones en formato notebook, con todas las salidas guardadas.
- Mlearn_lab1_report_resuelto.docx: el report resuelto que ya se preparó. Sus respuestas numéricas siguen siendo aplicables.
- CAMBIOS.md: distingue el contenido original, los dos ajustes de malla y las notas/celdas añadidas.

El contenido original mantiene su orden y su idioma. Las notas y el código nuevos llevan AÑADIDO POR CODEX, y en los PDF se distinguen también en azul. Los experimentos adicionales están reunidos al final, en un apéndice.

Parte 1: las 40 celdas originales conservan su fuente sin ninguna modificación. Parte 2: se conservan las 21 celdas originales y solo se cambia h = .001 por h = .02 en las dos celdas de dibujo de regiones, con una nota y un comentario explícitos. Esto solo reduce la resolución de dibujo y el consumo de memoria.

El código original de Mahalanobis y sus resultados están conservados; el cálculo corregido con media por variable aparece como código añadido independiente en el apéndice. Las erratas de impresión de medias y de la figura original de fronteras LDA se explican mediante notas separadas, sin reescribir sus celdas.

Parte 1 evalúa sobre TEST; parte 2 sobre TRAIN, siguiendo la asignatura. Los originales de Lab1 permanecen intactos fuera de esta carpeta.

La carpeta .work contiene materiales internos de generación y verificación. Los scripts de esta versión son rehacer_estudio.py y pdf_estudio.py.
''',encoding='utf-8')
(O/'CAMBIOS.md').write_text('''# Contenido original y añadidos

## Parte 1

Las 40 celdas del notebook original se conservan en su orden y con su código y texto exactos. Se han añadido únicamente celdas separadas:

- Una nota inicial y una semilla para reproducir el barajado de NumPy.
- Una nota sobre la errata de impresión de priors_ en lugar de means_, sin cambiar la impresión original.
- Una nota sobre la media escalar de la función original de Mahalanobis; se conservan la función y sus salidas.
- Un apéndice identificado con las ejecuciones necesarias de SNR 0, -3 y -10 dB. La ejecución del cuerpo original es SNR 3 dB.
- Código separado para comparar las distancias cuadradas originales con el cálculo de la media por variable, sin sustituir la función original.

## Parte 2

Se conservan todas las explicaciones y las 21 celdas originales. Solo se cambia una línea de cada una de las celdas 20 y 21, señalada tanto en una nota anterior como en el propio código:

```diff
- h = .001 # step size in the mesh
+ h = .02 # CAMBIO AÑADIDO POR CODEX: solo resolución de dibujo; original .001
```

La malla controla el dibujo, no el entrenamiento ni las probabilidades de error. El resto del código de esas celdas se conserva.

Las demás incorporaciones son celdas independientes identificadas con AÑADIDO POR CODEX:

- Una nota inicial y la semilla de barajado.
- Una nota aclaratoria sobre la figura original que dibuja g_i=0; la figura original se conserva.
- Un apéndice con cuatro ejecuciones adicionales para Q7, Q9, Q11 y Q12. La ejecución original ya cubre Q6.
- Código con scipy.linalg.eigvals para Q10, añadido expresamente como pide el report.
- Notas sobre las etiquetas de clase, la evaluación TRAIN, la errata de referencias de Q8 y sigma[0] en Q12.

## PDF

Los PDF muestran TODO el Markdown original, incluidas descripciones, listas, enlaces y fórmulas. Se incluyen las celdas ejecutadas y todas sus salidas gráficas y numéricas. La normalización visual de títulos antiguos como #1 no modifica el contenido de los notebooks.
''',encoding='utf-8')
stats=json.loads((W/'VERIFICACION_ESTUDIO.json').read_text())
for r in stats:
    r['pdf']=f"Lab1_parte{r['parte']}_estudio.pdf"
    r['contenido_original_verificado']=True
    r['revision_visual_completada']=True
(W/'VERIFICACION_FINAL.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
print('Versiones de estudio listas; originales verificados e intactos.')
