@echo off
REM Chess Engine Casley - Web Application Launcher
echo.
echo ============================================
echo   ♔ Chess Engine Casley v2.0 ♛
echo ============================================
echo.

REM Navigate to the correct directory
cd /d "%~dp0"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH.
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

REM Check if required packages are installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo ❌ Flask is not installed.
    echo Installing required packages...
    pip install flask flask-socketio flask-cors python-socketio torch torchvision numpy pillow
)

echo ✅ Starting Chess Engine Casley Web Application...
echo 🌐 Web interface will be available at: http://localhost:5000
echo.
python web_app.py

echo.
echo Thanks for playing Chess Engine Casley!
pause
