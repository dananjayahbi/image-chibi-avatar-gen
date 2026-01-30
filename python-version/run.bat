@echo off
echo ====================================
echo Running Chibi Pixelize
echo ====================================
echo.

:: Check if virtual environment exists
if not exist "venv\" (
    echo Error: Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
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

:: Check for .env file
if not exist ".env" (
    echo WARNING: .env file not found!
    echo The application may not work without an API key.
    echo Press Ctrl+C to cancel, or any key to continue anyway...
    pause
)

:: Run the application
echo Starting Chibi Pixelize...
echo.
python app.py

pause
