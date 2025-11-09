#!/bin/bash

# AI Video Generation System - Setup Script

echo "🎬 AI Video Generation System - Setup"
echo "======================================"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found Python $python_version"

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "Creating .env file..."
    cat > .env << EOF
# API Keys for AI Video Generation System
# Fill in your API keys below

OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
STABILITY_API_KEY=your_stability_api_key_here
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
EOF
    echo "✅ Created .env file - Please add your API keys!"
else
    echo "✅ .env file already exists"
fi

# Create output directories
echo ""
echo "Creating output directories..."
mkdir -p output/videos
mkdir -p output/images
mkdir -p output/audio

echo ""
echo "======================================"
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your API keys"
echo "2. Activate virtual environment: source venv/bin/activate"
echo "3. Run: python main.py --mode chat"
echo ""
echo "Or use the launcher: ./run.sh"
echo "======================================"

