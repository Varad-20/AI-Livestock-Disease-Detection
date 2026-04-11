@echo off
REM ========================================
REM Livestock Disease Detection - Startup
REM ========================================

cls
echo.
echo ============================================================
echo   AI-Based Early Disease Detection in Livestock
echo   Hackathon-Ready Demo Application
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo [✓] Python found
python --version

REM Check if requirements are installed
echo [*] Checking dependencies...
pip list | find "Flask" >nul
if %errorlevel% neq 0 (
    echo [!] Installing required packages...
    pip install -r requirements.txt
) else (
    echo [✓] All dependencies installed
)

REM Create models directory if it doesn't exist
if not exist "models" mkdir models
echo [✓] Models directory ready

REM Create data directory if it doesn't exist
if not exist "data" mkdir data
echo [✓] Data directory ready

REM Start the application
echo.
echo [*] Starting application...
echo.
python app.py

pause
