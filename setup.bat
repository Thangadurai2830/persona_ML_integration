@echo off
echo ================================================
echo    Persona Prediction System - Setup
echo ================================================
echo.

cd /d "C:\Users\l\OneDrive\Desktop\persona"

echo 1. Activating virtual environment...
call "venv\Scripts\activate.bat"

echo 2. Installing dependencies...
pip install -r requirements.txt

echo 3. Running migrations...
"C:\Users\l\OneDrive\Desktop\persona\venv\Scripts\python.exe" manage.py makemigrations
"C:\Users\l\OneDrive\Desktop\persona\venv\Scripts\python.exe" manage.py migrate

echo 4. Collecting static files...
"C:\Users\l\OneDrive\Desktop\persona\venv\Scripts\python.exe" manage.py collectstatic --noinput

echo.
echo ================================================
echo    Setup Complete! You can now run the server.
echo    Use: start_server.bat
echo ================================================
pause
