@echo off
REM Exercise Monitoring System - Run Script for Windows
echo ================================================
echo Exercise Monitoring System
echo Starting application...
echo ================================================
echo.
echo The application will open in your default browser.
echo Press Ctrl+C to stop the server.
echo.

REM Prefer python -m to avoid PATH issues with Streamlit
python -m streamlit run app.py

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start application
    echo Please make sure you have run .\install.bat first
    echo You can also try: python -m streamlit run app.py
    pause
)
