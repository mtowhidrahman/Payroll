#!/bin/bash
# Backend Server Startup Script

echo "=========================================="
echo "Starting Django Backend Server"
echo "=========================================="
echo ""

# Activate virtualenv
source ../venv/bin/activate

# Check if server is already running
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null ; then
    echo "WARNING: Port 8000 is already in use!"
    echo "Please stop the existing server first."
    exit 1
fi

echo "Starting server on http://localhost:8000"
echo "Press Ctrl+C to stop"
echo ""

# Run server
python manage.py runserver
