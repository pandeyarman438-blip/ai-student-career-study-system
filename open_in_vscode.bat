@echo off
title Open in Visual Studio Code
cd /d "%~dp0"
echo ==============================================================================
echo        AI-POWERED STUDENT CAREER STUDY SYSTEM
echo        Opening project folder in Visual Studio Code...
echo ==============================================================================
code .
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [NOTE] 'code' command was not found in your system PATH.
    echo To open in VS Code manually:
    echo   1. Open Visual Studio Code.
    echo   2. Click File -^> Open Folder...
    echo   3. Select: %~dp0
    echo.
    pause
)
