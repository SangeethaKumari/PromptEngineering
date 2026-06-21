#!/bin/bash
set -e

# Change directory to script location
cd "$(dirname "$0")"

# Check for GEMINI_API_KEY in environment or .env
if [ -z "$GEMINI_API_KEY" ] && [ ! -f .env ] && [ ! -f backend/.env ]; then
    echo "========================================================================="
    echo "WARNING: GEMINI_API_KEY is not set in the environment or in a .env file."
    echo "Please create a .env file in the project root containing:"
    echo "GEMINI_API_KEY=your_api_key"
    echo "========================================================================="
fi

echo "Setting up Python virtual environment with uv..."
uv venv

# Activate virtualenv and install dependencies
source .venv/bin/activate
echo "Installing dependencies..."
uv pip install -r backend/requirements.txt

echo "Starting FastAPI server on http://127.0.0.1:8090..."
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8090
