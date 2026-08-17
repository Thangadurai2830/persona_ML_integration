@echo off
echo ========================================
echo   PersonaPredict AI - Production Server
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo ERROR: Virtual environment not found!
    echo Please run setup_production.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment!
    pause
    exit /b 1
)

echo ✓ Virtual environment activated

REM Set production environment variables
set DJANGO_SETTINGS_MODULE=persona_project.settings
set PYTHONPATH=%CD%
set DJANGO_DEBUG=False

REM Check if waitress is installed
python -c "import waitress" 2>nul
if %errorlevel% neq 0 (
    echo Installing Waitress production server...
    pip install waitress
)

REM Run database migrations (safe to run multiple times)
echo Running database migrations...
python manage.py makemigrations --verbosity=0
python manage.py migrate --verbosity=0

REM Collect static files for production
echo Collecting static files for production...
python manage.py collectstatic --noinput --verbosity=0

REM Kill any existing Django development servers
taskkill /F /IM python.exe /FI "WINDOWTITLE eq *runserver*" 2>nul

echo.
echo ========================================
echo   🚀 PRODUCTION SERVER STARTING
echo ========================================
echo.
echo ✅ Server Type: Waitress WSGI (Production Grade)
echo ✅ No Development Warnings
echo ✅ Optimized Performance
echo ✅ Multi-threaded Processing
echo.
echo 🌐 Application URL: http://127.0.0.1:8000
echo ⚙️  Admin Panel: http://127.0.0.1:8000/admin/
echo 📊 Dashboard: http://127.0.0.1:8000/dashboard/
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

REM Start Waitress production server with optimized settings
waitress-serve ^
    --host=127.0.0.1 ^
    --port=8000 ^
    --threads=6 ^
    --connection-limit=1000 ^
    --cleanup-interval=30 ^
    --channel-timeout=120 ^
    --max-request-body-size=1048576 ^
    persona_project.wsgi:application

echo.
echo ========================================
echo   Production Server Stopped
echo ========================================
echo.
pause
