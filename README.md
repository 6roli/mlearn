# MLEARN – Machine Learning

Todo el material de la asignatura en un solo repo: teoría, ejercicios y labs.

## Estructura

```
MLEARN/
├── teoria/
│   ├── apuntes/    Slides de los profes con mis anotaciones
│   ├── slides/     Slides limpias (última versión, descargada el 2026-12-04)
│   └── examenes/   Finales pasados (T = teoría, P = problemas), hasta 2021
├── ejercicios/     Hojas de ejercicios por tema
├── lab/            Lab0 … Lab8 (notebooks, datos, guías e informes)
├── requirements.txt
├── iniciar_lab.bat / iniciar_lab.ps1   Abren una terminal con el entorno activado
└── README.md
```

## Temas de teoría

| Tema | Nombre | Págs. apuntes / slides | Lab relacionado |
|---|---|---|---|
| T0 | Math Fundamentals | – / slides | – |
| T1 | Introduction | 50 / 49 | Lab0 – EDA |
| T2 | Decision Theory | 102 / 85 | Lab1 – MAP / Gauss |
| T3 | Feature Selection | 50 / 42 | Lab2 – PCA / MDA |
| T4.1 | KNN | 42 / 41 | Lab3 – KNN, Lab4 – Cross-Validation |
| T4.2 | SVM | 50 / 43 | Lab5 – SVM |
| T4.3 | Neural Networks | 99 / 99 | Lab6 – NN |
| T4.4 | Trees | 38 / 38 | Lab7 – DT/RF |
| T5 | Evaluation, Selection & Combination of Classifiers | – / 60 | Lab8 – Ensembles |
| T6 | Unsupervised | – / 74 | – |

## Entorno (labs)

Python 3.13. La primera vez:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

Después: doble clic en `iniciar_lab.bat`, o en PowerShell `.\iniciar_lab.ps1`.
En VS Code, abre la carpeta `MLEARN`: el intérprete `.venv` se selecciona solo.

## Recent exams

`examens_recents/` contains five exam PDFs from 2021, 2022 (two versions), 2024 and 2025. Filenames containing `Solutions` or `solved` identify supplied solutions; the 2025 file is not labelled as solved.

## Pendiente
- Ejercicios de T4.3.

## Recursos
- Repo de un compañero con resúmenes por tema: https://github.com/Marcel02/MLEARN
