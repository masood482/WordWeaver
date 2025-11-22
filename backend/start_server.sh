#!/bin/bash
# ABOUTME: Startup script for WordWeaver Django backend server
# ABOUTME: Runs the development server on port 8002

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

python manage.py runserver 8002
