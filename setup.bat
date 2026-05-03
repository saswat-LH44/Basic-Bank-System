@echo off
echo === Net Banking Setup ===
echo.

echo [1/3] Creating virtual environment...
py -m venv .venv
if not exist ".venv\Scripts\activate.bat" (
    echo Trying with 'python' command instead...
    python -m venv .venv
)
if not exist ".venv\Scripts\activate.bat" (
    echo ERROR: Could not create virtual environment.
    echo Make sure Python is installed correctly.
    pause
    exit /b 1
)
echo Virtual environment created successfully.
echo.

echo [2/3] Activating virtual environment...
call .venv\Scripts\activate.bat
echo Activated.
echo.

echo [3/3] Installing required packages into .venv...
.venv\Scripts\pip install -r requirements.txt
echo.

echo === Setup Complete! ===
echo.

echo Setting up database and tables...
python head.py
echo.

echo Starting Net Banking App...
echo.
python main.py

pause