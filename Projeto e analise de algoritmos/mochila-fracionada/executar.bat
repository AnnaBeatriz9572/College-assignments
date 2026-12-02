@echo off
chcp 65001 >nul
cd /d "%~dp0"
py -3 --version >nul 2>&1
if errorlevel 1 (
    python main.py --abrir
) else (
    py -3 main.py --abrir
)
pause
