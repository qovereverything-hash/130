@echo off
REM Emotional Auto-Responder Setup Script for Windows
REM This script sets up the environment and runs the system

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║    EMOTIONAL AUTO-RESPONDER - SETUP                            ║
echo ║    Windows Batch Setup Script                                  ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo    Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo ✅ Python detected

REM Install required packages
echo.
echo Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Error installing dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed

REM Download NLTK data
echo.
echo Downloading NLTK data...
python -m textblob.download_corpora

if errorlevel 1 (
    echo ⚠️  Warning: Could not download NLTK data automatically
    echo    This may be needed for full functionality
)

echo ✅ Setup complete!
echo.
echo 📍 Next steps:
echo    1. Run: python quick_start.py
echo    2. Or: python conversation_manager.py (interactive mode)
echo    3. Or: python api_server.py (REST API server)
echo    4. See README.md for more information
echo.
pause
