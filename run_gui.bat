@echo off
REM Chess Engine Casley - GUI Launcher (Windows)
echo.
echo ============================================
echo   ♔ Chess Engine Casley v2.0 ♛
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH.
    echo Please install Python 3.6+ from https://python.org
    pause
    exit /b 1
)

REM Check if required packages are installed
python -c "import tkinter" >nul 2>&1
if errorlevel 1 (
    echo ❌ tkinter is not available.
    echo Please reinstall Python with tkinter support.
    pause
    exit /b 1
)

echo ✅ Starting Chess Engine Casley GUI...
python chess_launcher.py gui

echo.
echo Thanks for playing Chess Engine Casley!
pause

