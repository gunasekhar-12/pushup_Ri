@echo off
REM Exercise Monitoring System - Installation Script for Windows
echo ================================================
echo Exercise Monitoring System - Setup
echo ================================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo Step 1: Verifying pip...
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip not found for this Python installation
    echo Attempting to ensure pip is installed...
    python -m ensurepip --upgrade
)

echo Step 2: Upgrading pip (safe to skip if already latest)...
python -m pip install --upgrade pip

echo Step 3: Installing required packages...
echo.
python -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install packages
    pause
    exit /b 1
)

echo.
echo ================================================
echo Installation completed successfully!
echo ================================================
echo.
echo To run the application, execute: .\run.bat
echo Or manually run: python -m streamlit run app.py
echo.
pause
