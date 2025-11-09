# 🚀 START HERE - Quick Setup Guide

Welcome! Follow these simple steps to get started:

## Step 1: Setup (One-time)

### On Mac/Linux:
```bash
./setup.sh
```

### On Windows:
```bash
setup.bat
```

This will:
- Create a virtual environment
- Install all dependencies
- Create a `.env` file for your API keys
- Create output directories

## Step 2: Add Your API Keys

Edit the `.env` file and add your OpenAI API key (minimum required):

```bash
OPENAI_API_KEY=sk-your-actual-key-here
```

**Get your OpenAI API key:** https://platform.openai.com/api-keys

## Step 3: Test Your Setup

```bash
python test_setup.py
```

This will verify everything is working correctly.

## Step 4: Start Using It!

### Option 1: Chat Interface (Easiest!)

**Mac/Linux:**
```bash
./run.sh
```

**Windows:**
```bash
run.bat
```

**Or directly:**
```bash
python main.py --mode chat
```

Then just chat naturally:
```
You: I want to create an anime episode about a hero

🤖 Assistant: That sounds great! Tell me more...

You: generate
```

### Option 2: Command Line

```bash
python main.py --mode cli --instruction "Create a 30-minute anime episode" --style anime --duration 30
```

### Option 3: API Server

```bash
python main.py --mode api
```

Then visit: http://localhost:8000

## Need Help?

- Check `README.md` for full documentation
- Check `QUICKSTART.md` for detailed examples
- Run `python test_setup.py` to diagnose issues

## Quick Commands Reference

```bash
# Chat mode (recommended)
python main.py --mode chat

# Generate short video
python main.py --mode cli --instruction "A beautiful sunset" --short --duration 30

# Generate full episode
python main.py --mode cli --instruction "Anime episode about magic" --style anime --duration 30

# Start API server
python main.py --mode api
```

---

**That's it! You're ready to create amazing AI videos! 🎬**

