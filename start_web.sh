#!/bin/bash

# Start the web interface

echo "🎬 Starting AI Video Generation System..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run setup first: ./setup.sh"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if .env file exists
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    echo "Please create .env file with your API keys"
    exit 1
fi

# Start API server in background
echo "🚀 Starting API server on http://localhost:8000..."
python main.py --mode api &
API_PID=$!

# Wait a moment for server to start
sleep 3

# Open web interface in browser
echo "🌐 Opening web interface in your browser..."
echo ""
echo "The web interface will open automatically."
echo "If it doesn't, open: web_ui.html in your browser"
echo ""
echo "API server is running on: http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"

# Open the HTML file
if command -v open &> /dev/null; then
    open web_ui.html
elif command -v xdg-open &> /dev/null; then
    xdg-open web_ui.html
fi

# Wait for user to stop
wait $API_PID

