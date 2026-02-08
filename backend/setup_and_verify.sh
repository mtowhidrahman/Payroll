#!/bin/bash
# Backend Setup and Verification Script

echo "=========================================="
echo "STEP 1: Backend Setup"
echo "=========================================="

# Activate virtualenv (Windows)
echo "Activating virtualenv..."
source ../venv/Scripts/activate 2>/dev/null || . ../venv/Scripts/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Apply migrations
echo "Applying migrations..."
python manage.py migrate

# Check database connection
echo "Checking database connection..."
python manage.py check --database default

echo ""
echo "=========================================="
echo "STEP 2: Verify Installed Apps"
echo "=========================================="
python manage.py showmigrations

echo ""
echo "=========================================="
echo "STEP 3: Create Superuser (if needed)"
echo "=========================================="
echo "Run: python manage.py createsuperuser"
echo "Email: admin@payroll.com"
echo "Password: admin123"

echo ""
echo "=========================================="
echo "STEP 4: Start Server"
echo "=========================================="
echo "Run: python manage.py runserver"
echo "Server will start at http://localhost:8000"
