@echo off
setlocal
cd /d "%~dp0"
set "PYTHONPATH="
set "PYTHONHOME="
if exist ".entorno\Scripts\python.exe" goto paquetes
python -c "import sys; sys.exit(sys.version_info < (3,11))" >nul 2>&1
if errorlevel 1 goto launcher
python -m venv .entorno
if errorlevel 1 goto fallo
goto paquetes
:launcher
py -3 -c "import sys; sys.exit(sys.version_info < (3,11))" >nul 2>&1
if errorlevel 1 goto falta
py -3 -m venv .entorno
if errorlevel 1 goto fallo
:paquetes
".entorno\Scripts\python.exe" -m pip install --upgrade -r requirements.txt
if errorlevel 1 goto fallo
".entorno\Scripts\python.exe" consola.py diagnostico
if errorlevel 1 goto fallo
echo Listo. Para volver a iniciar, usa ABRIR.cmd
call ABRIR.cmd
exit /b
:falta
echo Instala Python 3.11 o posterior desde python.org con pip y vuelve a intentarlo.
pause
exit /b 1
:fallo
echo No se completo la instalacion. Revisa tu conexion y los mensajes anteriores.
pause
exit /b 1
