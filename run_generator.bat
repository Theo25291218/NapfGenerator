@echo off
cd /d "%~dp0"

REM Blender-Pfad ggf. anpassen:
set BLENDER=C:\Program Files\Blender Foundation\Blender 5.1\blender.exe

if not exist "%BLENDER%" (
  echo Blender wurde nicht gefunden:
  echo %BLENDER%
  echo.
  echo Bitte den Pfad in run_generator.bat anpassen.
  pause
  exit /b
)

"%BLENDER%" --background --python "%~dp0scripts\generate.py" -- --name Grogu --design facetten
pause
