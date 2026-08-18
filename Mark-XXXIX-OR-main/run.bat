@echo off
title F.R.I.D.A.Y. AI Assistant — MARK XXXIX
cd /d "%~dp0"
set PYTHONIOENCODING=utf-8
echo ========================================================
echo   Starting F.R.I.D.A.Y. AI Assistant...
echo ========================================================
"D:\siuu\.venv313\Scripts\python.exe" main.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo An error occurred while running F.R.I.D.A.Y.
    pause
)
