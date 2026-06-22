@echo off
title Ask ChatGPT – Installer
echo.
echo  ===================================================
echo    Ask ChatGPT  ^|  Windows Context Menu Extension
echo  ===================================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python not found. Install Python 3.10+ from python.org
    pause
    exit /b 1
)

python "%~dp0install.py" %1

echo.
pause
