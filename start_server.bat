@echo off
echo ========================================
echo   PersonaPredict AI - Development Server
echo ========================================
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo ✓ Virtual environment activated

REM Run database migrations
echo Running database migrations...
python manage.py makemigrations --verbosity=0
python manage.py migrate --verbosity=0

REM Start the Django development server
echo.
echo ========================================
echo   📝 DEVELOPMENT SERVER STARTING
echo ========================================
echo.
echo ⚠️  Development Mode: Includes Django warning (this is normal)
echo 🔧 Features: Hot reload, debugging, development tools
echo 📍 Port: 8001 (different from production port 8000)
echo.
echo 🌐 Application URL: http://127.0.0.1:8001
echo ⚙️  Admin Panel: http://127.0.0.1:8001/admin/
echo 📊 Dashboard: http://127.0.0.1:8001/dashboard/
echo.
echo 💡 For production (no warnings): Use start_production.bat
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

python manage.py runserver 127.0.0.1:8001 --verbosity=1

echo.
echo ========================================
echo   Development Server Stopped
echo ========================================
pause
