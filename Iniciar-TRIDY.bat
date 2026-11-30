@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 goto python
py -3.11 --version >nul 2>&1
if errorlevel 1 goto python
py -3.11 launch_tridy.py
goto end
:python
where python >nul 2>&1
if errorlevel 1 (
 echo Instale Python 3.11 desde https://www.python.org/downloads/
 goto end
)
python launch_tridy.py
:end
pause
