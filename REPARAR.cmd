@echo off
setlocal
cd /d "%~dp0"
set "PYTHONPATH="
set "PYTHONHOME="
set "ENVFAEL=%~dp0.entorno\Scripts"
if not exist "%ENVFAEL%\python.exe" (
  echo Primero ejecuta INSTALAR.cmd y vuelve a abrir REPARAR.cmd.
  pause
  exit /b
)
"%ENVFAEL%\python.exe" "%~dp0reparar.py"
pause
