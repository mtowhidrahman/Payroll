@echo off
echo ==========================================
echo Restarting Django Backend Server
echo ==========================================
echo.

REM Kill existing server on port 8000
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8000" ^| findstr "LISTENING"') do (
    echo Stopping process %%a...
    taskkill /F /PID %%a >nul 2>&1
)

timeout /t 2 /nobreak >nul

REM Activate virtualenv
call ..\venv\Scripts\activate.bat

echo Starting server on http://localhost:8000
echo Press Ctrl+C to stop
echo.

REM Run server
python manage.py runserver

pause
