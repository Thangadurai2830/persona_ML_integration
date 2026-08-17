@echo off
echo ========================================
echo   PersonaPredict AI - Production Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo ✓ Python found

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

echo ✓ Virtual environment activated

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo ✓ Dependencies installed

REM Run migrations
echo Running database migrations...
python manage.py makemigrations
python manage.py migrate
if %errorlevel% neq 0 (
    echo ERROR: Failed to run migrations
    pause
    exit /b 1
)

echo ✓ Database migrations completed

REM Collect static files
echo Collecting static files...
python manage.py collectstatic --noinput
if %errorlevel% neq 0 (
    echo ERROR: Failed to collect static files
    pause
    exit /b 1
)

echo ✓ Static files collected

REM Create superuser (optional)
echo.
set /p create_superuser="Create superuser account? (y/n): "
if /i "%create_superuser%"=="y" (
    python manage.py createsuperuser
)

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Your PersonaPredict AI application is ready!
echo.
echo To start the development server:
echo   python manage.py runserver 127.0.0.1:8001
echo.
echo To start the production server:
echo   gunicorn persona_project.wsgi:application --bind 0.0.0.0:8000
echo.
echo Access your application at:
echo   Development: http://127.0.0.1:8001
echo   Production:  http://your-domain.com:8000
echo.
echo For admin panel access:
echo   http://127.0.0.1:8001/admin/
echo.
pause
