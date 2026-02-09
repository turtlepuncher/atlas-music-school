@echo off
REM ATLAS Music School - Quick Start Script for Windows
REM This script sets up and runs the Streamlit app

echo 🎵 ATLAS Music School - Streamlit App
echo ======================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.9 or higher from https://www.python.org
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✅ Python found: %PYTHON_VERSION%
echo.

REM Check if in the right directory
if not exist "app.py" (
    echo ❌ app.py not found
    echo Please run this script from the project root directory
    pause
    exit /b 1
)

echo 📦 Installing dependencies...
pip install -q -r requirements.txt >nul 2>&1

if %errorlevel% neq 0 (
    echo ⚠️  Some dependencies may not have installed properly
    echo Attempting to continue anyway...
)

echo ✅ Dependencies ready
echo.

REM Check if Excel file exists
if not exist "Copy of ! ! ALTAS.xlsx" (
    echo ⚠️  Warning: Excel file 'Copy of ! ! ALTAS.xlsx' not found
    echo The app may not work properly without it.
    echo.
)

echo 🚀 Launching Streamlit app...
echo.
echo 📍 Your app will open at: http://localhost:8501
echo.
echo 💡 Tips:
echo    - Press 'C' to clear cache
echo    - Press 'R' to rerun
echo    - Press 'Q' to quit
echo.
echo ======================================
echo.

REM Run Streamlit
python -m streamlit run app.py

pause
