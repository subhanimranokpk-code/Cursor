# 🌐 How to Use in Chrome (Web Interface)

## Quick Start - Web Interface

### Step 1: Start the API Server

Open a terminal and run:

```bash
python main.py --mode api
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Keep this terminal window open!**

### Step 2: Open the Web Interface

**Option A: Easy Way (Mac/Linux)**
```bash
./start_web.sh
```

**Option B: Manual Way**
1. Open Chrome
2. Press `Cmd+O` (Mac) or `Ctrl+O` (Windows/Linux)
3. Navigate to your project folder
4. Open `web_ui.html`

**Option C: Direct URL**
1. Make sure API server is running (Step 1)
2. In Chrome, go to: `file:///Users/subhan/Desktop/AI%20project/web_ui.html`
   (Replace with your actual path)

### Step 3: Use It!

1. **Chat with the AI** - Type your video ideas in the chat box
2. **Click "Generate Video"** - When you're ready to create
3. **Wait for completion** - The video will be generated and saved

## Example Usage

1. Start API: `python main.py --mode api`
2. Open `web_ui.html` in Chrome
3. Type: "I want to create an anime episode about a hero"
4. Chat back and forth
5. Click "Generate Video" when ready

## Alternative: Command Line Chat

If you prefer command line:

```bash
python main.py --mode chat
```

## Troubleshooting

**"Could not connect to server"**
- Make sure API server is running: `python main.py --mode api`
- Check that it's running on port 8000

**Web page doesn't load**
- Make sure you're opening `web_ui.html` directly
- Or use the file:// URL in Chrome

**API errors**
- Check your `.env` file has the correct API key
- Make sure you've run `./setup.sh` first

