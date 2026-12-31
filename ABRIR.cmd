@echo off
setlocal
cd /d "%~dp0"
set "PYTHONPATH="
set "PYTHONHOME="
set "ENVFAEL=%~dp0.entorno\Scripts"
if not exist "%ENVFAEL%\python.exe" (
  call INSTALAR.cmd
  exit /b
)
start "" "%ENVFAEL%\pythonw.exe" "%~dp0fael.py"
