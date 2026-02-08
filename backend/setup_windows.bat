@echo off
REM Backend Setup Script for Windows

echo ==========================================
echo STEP 1: Backend Setup
echo ==========================================

REM Activate virtualenv
echo Activating virtualenv...
call ..\venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Apply migrations
echo Applying migrations...
python manage.py migrate

REM Check database connection
echo Checking database connection...
python manage.py check --database default

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo Next steps:
echo 1. Create demo data: python manage.py shell ^< create_demo_data.py
echo 2. Start server: python manage.py runserver
echo.

pause
