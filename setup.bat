@echo off
REM AI Video Generation System - Setup Script for Windows

echo 🎬 AI Video Generation System - Setup
echo ======================================
echo.

REM Check Python version
echo Checking Python version...
python --version
if errorlevel 1 (
    echo ❌ Python not found! Please install Python 3.8 or higher
    exit /b 1
)

REM Create virtual environment
echo.
echo Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ❌ Failed to create virtual environment
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Failed to install dependencies
    exit /b 1
)

REM Create .env file if it doesn't exist
if not exist .env (
    echo.
    echo Creating .env file...
    (
        echo # API Keys for AI Video Generation System
        echo # Fill in your API keys below
        echo.
        echo OPENAI_API_KEY=your_openai_api_key_here
        echo ANTHROPIC_API_KEY=your_anthropic_api_key_here
        echo STABILITY_API_KEY=your_stability_api_key_here
        echo ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
    ) > .env
    echo ✅ Created .env file - Please add your API keys!
) else (
    echo ✅ .env file already exists
)

REM Create output directories
echo.
echo Creating output directories...
if not exist output mkdir output
if not exist output\videos mkdir output\videos
if not exist output\images mkdir output\images
if not exist output\audio mkdir output\audio

echo.
echo ======================================
echo ✅ Setup complete!
echo.
echo Next steps:
echo 1. Edit .env file and add your API keys
echo 2. Run: run.bat
echo.
echo Or run directly: python main.py --mode chat
echo ======================================

