@echo off
echo ==========================================
echo Starting Django Backend Server
echo ==========================================
echo.

REM Activate virtualenv
call ..\venv\Scripts\activate.bat

REM Check if server is already running
netstat -ano | findstr ":8000" >nul
if %errorlevel% == 0 (
    echo WARNING: Port 8000 is already in use!
    echo Please stop the existing server first.
    pause
    exit /b 1
)

echo Starting server on http://localhost:8000
echo Press Ctrl+C to stop
echo.

REM Run server
python manage.py runserver

pause
