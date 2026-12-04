# Lab1 para estudiar

**Documento principal:** `Mlearn_lab1_report_estudio.pdf`. Está íntegramente en inglés y reúne las doce preguntas, el código correspondiente justo debajo de cada una, los resultados de las ejecuciones, 16 figuras y las explicaciones. Cada pregunta identifica el notebook original y sus apartados relacionados, con referencias a celdas cuando corresponde. Incluye índice enlazado y marcadores Q1-Q12. Las gráficas de estudio añadidas están identificadas expresamente. Es la guía única de estudio solicitada; los archivos que se describen a continuación son material anterior de apoyo.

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
