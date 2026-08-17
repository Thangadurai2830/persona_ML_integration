@echo off
title PersonaPredict AI - Production Server Ready
color 0A

echo.
echo ============================================================
echo 🚀 PERSONA PREDICTION SYSTEM - PRODUCTION READY
echo ============================================================
echo ✅ Using Waitress WSGI Production Server
echo ✅ No Django development warnings  
echo ✅ Advanced AI-powered interface
echo 🌐 Server URL: http://127.0.0.1:8000
echo 🛑 Press Ctrl+C to stop server
echo ============================================================
echo.

cd /d "%~dp0"
python start_production_server.py

echo.
echo Server stopped. Press any key to exit...
pause >nul
