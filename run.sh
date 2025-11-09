#!/bin/bash

# AI Video Generation System - Launcher Script

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run setup first: ./setup.sh"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if .env file exists and has API key
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    echo "Please create .env file with your API keys"
    exit 1
fi

# Check if OPENAI_API_KEY is set
if grep -q "your_openai_api_key_here" .env; then
    echo "⚠️  Warning: Please update your API keys in .env file"
    echo ""
fi

# Run the main script
echo "🚀 Starting AI Video Generation System..."
echo ""

# Default to chat mode if no arguments
if [ $# -eq 0 ]; then
    python main.py --mode chat
else
    python main.py "$@"
fi

