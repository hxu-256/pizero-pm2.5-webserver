#!/bin/bash
# Development mode - run locally without installing to system

echo "Starting Temperature Monitor in Development Mode..."
echo "Frontend: http://localhost:5000"
echo "API: http://localhost:5000/api/temp"
echo ""
echo "Press Ctrl+C to stop"
echo ""

cd "$(dirname "$0")/backend"

python3 app.py
