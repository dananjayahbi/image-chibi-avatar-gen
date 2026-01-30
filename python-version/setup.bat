@echo off
echo ====================================
echo Chibi Pixelize Setup Script
echo ====================================
echo.

:: Check if virtual environment exists
if exist "venv\" (
    echo Virtual environment already exists.
    echo.
) else (
    echo Creating virtual environment...
    python -m venv venv
    if %ERRORLEVEL% NEQ 0 (
        echo Error: Failed to create virtual environment.
        echo Make sure Python is installed and added to PATH.
        pause
        exit /b 1
    )
    echo Virtual environment created successfully!
    echo.
)

:: Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if %ERRORLEVEL% NEQ 0 (
    echo Error: Failed to activate virtual environment.
    pause
    exit /b 1
)
echo.

:: Install requirements
echo Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Error: Failed to install dependencies.
    pause
    exit /b 1
)
echo.

:: Check for .env file
if exist ".env" (
    echo .env file found.
) else (
    echo.
    echo WARNING: .env file not found!
    echo Please create a .env file with your Google API key.
    echo You can copy .env.example and add your API key.
    echo.
)

echo ====================================
echo Setup completed successfully!
echo ====================================
echo.
echo To run the application:
echo 1. Make sure your virtual environment is activated
echo 2. Ensure .env file has your API_KEY
echo 3. Run: python app.py
echo.
pause
