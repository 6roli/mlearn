@echo off
rem Abre una consola con el entorno activado, sin iniciar Jupyter.
if not exist "%~dp0.venv\Scripts\activate.bat" (
  echo No se encuentra el entorno .venv.
  pause
  exit /b 1
)
cd /d "%~dp0"
cmd /k call "%~dp0.venv\Scripts\activate.bat"
