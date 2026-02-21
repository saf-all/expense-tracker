@echo off
echo ========================================
echo AI Expense Tracker - Quick Start
echo FREE AI with Google Gemini
echo ========================================
echo.

echo [1/4] Checking dependencies...
pip show google-generativeai >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
) else (
    echo Dependencies OK
)

echo.
echo [2/4] Checking .env file...
if not exist .env (
    echo WARNING: .env file not found!
    echo Please create .env file with your FREE Google Gemini API key
    echo Get it here: https://makersuite.google.com/app/apikey
    echo Example: GEMINI_API_KEY=AIza...your-key
    pause
)

echo.
echo [3/4] Creating directories...
if not exist static\uploads mkdir static\uploads
echo Directories OK

echo.
echo [4/4] Starting server...
echo.
echo ========================================
echo Server will start on http://localhost:5001
echo Press Ctrl+C to stop
echo ========================================
echo.

python app.py
