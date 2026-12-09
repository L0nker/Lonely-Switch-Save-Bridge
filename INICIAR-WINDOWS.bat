@echo off
chcp 65001 >nul
cd /d "%~dp0"

if exist "%~dp0LonelySwitchSaveBridge.exe" (
  start "" "%~dp0LonelySwitchSaveBridge.exe"
  exit /b 0
)

where py >nul 2>nul
if %errorlevel%==0 (
  py -3 -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
  if errorlevel 1 goto python_version_error
  py -3 lonely_switch_save_bridge.py
) else (
  python -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
  if errorlevel 1 goto python_version_error
  python lonely_switch_save_bridge.py
)
if errorlevel 1 pause
goto :eof

:python_version_error
echo O executavel pronto e recomendado. Baixe LonelySwitchSaveBridge.exe em:
echo https://github.com/L0nker/Lonely-Switch-Save-Bridge/releases
pause
