@echo off
title Ask ChatGPT – Uninstaller
echo.
echo  ===================================================
echo    Ask ChatGPT  ^|  Uninstaller
echo  ===================================================
echo.

echo Removing registry keys...
reg delete "HKCU\Software\Classes\*\shell\AskChatGPT" /f >nul 2>&1
if errorlevel 1 (
    echo  Registry keys already removed or not found.
) else (
    echo  Registry keys removed.
)

echo Removing installed files...
set "INSTALL_DIR=%LOCALAPPDATA%\AskChatGPT"
if exist "%INSTALL_DIR%" (
    rmdir /s /q "%INSTALL_DIR%"
    echo  Removed: %INSTALL_DIR%
) else (
    echo  Install folder not found (already removed?)
)

echo.
echo  Done! Right-click menu entry has been removed.
echo  (You may need to restart File Explorer to see the change)
echo.
pause
