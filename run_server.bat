@echo off
echo ========================================
echo   PersonaPredict AI - Server Manager
echo ========================================
echo.

REM Stop any running Django servers
echo Stopping any running Django servers...
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak >nul

REM Clear any port conflicts
echo Checking for port conflicts...
netstat -an | find ":8000" >nul
if %errorlevel% equ 0 (
    echo Warning: Port 8000 is in use. Attempting to free it...
    for /f "tokens=5" %%a in ('netstat -ano ^| find ":8000" ^| find "LISTENING"') do (
        taskkill /PID %%a /F 2>nul
    )
)

netstat -an | find ":8001" >nul
if %errorlevel% equ 0 (
    echo Warning: Port 8001 is in use. Attempting to free it...
    for /f "tokens=5" %%a in ('netstat -ano ^| find ":8001" ^| find "LISTENING"') do (
        taskkill /PID %%a /F 2>nul
    )
)

echo.
echo Select server type:
echo [1] Production Server (Port 8000) - No warnings, production-ready
echo [2] Development Server (Port 8001) - With hot reload for development
echo [3] Exit
echo.
set /p choice="Enter your choice (1-3): "

if "%choice%"=="1" (
    echo.
    echo Starting Production Server...
    call start_production.bat
) else if "%choice%"=="2" (
    echo.
    echo Starting Development Server...
    call start_server.bat
) else if "%choice%"=="3" (
    echo Exiting...
    exit /b 0
) else (
    echo Invalid choice. Please run the script again.
    pause
    exit /b 1
)
