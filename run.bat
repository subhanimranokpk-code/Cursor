@echo off
REM AI Video Generation System - Launcher Script for Windows

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found!
    echo Please run setup first: setup.bat
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if .env file exists
if not exist ".env" (
    echo ❌ .env file not found!
    echo Please create .env file with your API keys
    exit /b 1
)

REM Run the main script
echo 🚀 Starting AI Video Generation System...
echo.

REM Default to chat mode if no arguments
if "%1"=="" (
    python main.py --mode chat
) else (
    python main.py %*
)

