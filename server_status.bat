@echo off
echo ========================================
echo   PersonaPredict AI - Server Status
echo ========================================
echo.

echo Checking server status...
echo.

REM Check port 8000 (Production)
netstat -an | find ":8000" | find "LISTENING" >nul
if %errorlevel% equ 0 (
    echo ✅ PRODUCTION SERVER RUNNING
    echo    Port: 8000
    echo    URL: http://127.0.0.1:8000
    echo    Status: No development warnings
    echo    Server: Waitress WSGI
    echo.
) else (
    echo ❌ Production server not running (Port 8000)
    echo.
)

REM Check port 8001 (Development)
netstat -an | find ":8001" | find "LISTENING" >nul
if %errorlevel% equ 0 (
    echo ⚠️  DEVELOPMENT SERVER RUNNING
    echo    Port: 8001
    echo    URL: http://127.0.0.1:8001
    echo    Status: Shows development warning (normal)
    echo    Server: Django built-in
    echo.
) else (
    echo ❌ Development server not running (Port 8001)
    echo.
)

echo ========================================
echo   Quick Actions:
echo ========================================
echo [1] Start Production Server (Enhanced - NO warnings)
echo [2] Start Development Server (With warnings - not recommended)
echo [3] Stop All Servers
echo [4] Open Enhanced Application in Browser
echo [5] Run Enhanced System Tests
echo [6] Exit
echo.
set /p action="Choose an action (1-6): "

if "%action%"=="1" (
    echo Starting enhanced production server...
    start cmd /c run_production_server.bat
) else if "%action%"=="2" (
    echo Starting development server (not recommended)...
    start cmd /c start_server.bat
) else if "%action%"=="3" (
    echo Stopping all servers...
    taskkill /F /IM python.exe 2>nul
    taskkill /F /IM waitress-serve.exe 2>nul
    echo All servers stopped.
    pause
) else if "%action%"=="4" (
    echo Opening enhanced application...
    start http://127.0.0.1:8000
) else if "%action%"=="5" (
    echo Running enhanced system tests...
    start cmd /k python test_scoring_system.py
) else if "%action%"=="6" (
    exit /b 0
) else (
    echo Invalid choice.
)

pause
