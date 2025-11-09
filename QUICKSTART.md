# Quick Start Guide

## Installation

1. **Clone or navigate to the project directory:**
```bash
cd "/Users/subhan/Desktop/AI project"
```

2. **Create a virtual environment (recommended):**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up API keys:**
   Create a `.env` file in the project root:
```bash
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=your-key-here
STABILITY_API_KEY=your-key-here
ELEVENLABS_API_KEY=your-key-here
```

## Your First Video

### Option 1: Chat Interface (Easiest!)

Start the chat interface:
```bash
python main.py --mode chat
```

Then just chat naturally:
```
You: I want to create an anime episode about a hero

🤖 Assistant: That sounds great! Tell me more about the hero...

You: A young student discovers they have magic powers

🤖 Assistant: Exciting! What kind of magic? And how long should the episode be?...

You: Elemental magic, 30 minutes

🤖 Assistant: Perfect! Any specific scenes or moments you want included?...

You: generate
```

The system will automatically extract all your requirements and create the video!

### Option 2: Command Line

Generate a short video:
```bash
python main.py --mode cli --instruction "A beautiful sunset over mountains" --style cinematic --short --duration 30
```

Generate a full episode:
```bash
python main.py --mode cli --instruction "Create a 30-minute anime episode about a young wizard learning magic" --style anime --duration 30
```

### Option 3: Python Script

Create a file `my_video.py`:
```python
from orchestrator.video_orchestrator import VideoOrchestrator

orchestrator = VideoOrchestrator()

# Generate your video
video = orchestrator.generate_video(
    instruction="Create a 30-minute anime episode about a hero's journey",
    style="anime",
    duration_minutes=30
)

print(f"Video saved to: {video}")
```

Run it:
```bash
python my_video.py
```

### Option 4: API Server

Start the server:
```bash
python main.py --mode api
```

In another terminal, make a request:
```bash
curl -X POST "http://localhost:8000/api/v1/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "instruction": "A cinematic cityscape at night",
    "style": "cinematic",
    "duration_minutes": 5
  }'
```

## Understanding the System

### ChatGPT Integration
The system uses ChatGPT for:
- **Natural conversation**: Chat naturally about your video ideas
- **Instruction parsing**: Automatically understands and extracts requirements
- **Instruction refinement**: Expands and improves your instructions
- **Contextual understanding**: Maintains conversation context

### The "Brain"
The system uses an intelligent reasoning engine that:
- Analyzes your instructions (with ChatGPT help)
- Plans story arcs for long episodes
- Makes creative decisions
- Optimizes the generation pipeline

### Generation Pipeline
1. **Analysis**: Understands your request
2. **Planning**: Creates story structure and scene breakdown
3. **Generation**: Creates visuals, audio, and video segments
4. **Composition**: Combines everything into final video

### Output Structure
```
output/
├── videos/     # Final video files
├── images/     # Generated images
└── audio/      # Generated audio files
```

## Tips

1. **Be specific**: Detailed instructions produce better results
2. **Style matters**: Choose "anime", "cinematic", or "realistic"
3. **Duration**: For episodes, 30-40 minutes works best
4. **API Keys**: You need at least OpenAI API key for basic functionality

## Troubleshooting

**Import errors?**
- Make sure you've installed all dependencies: `pip install -r requirements.txt`

**API errors?**
- Check your `.env` file has valid API keys
- Ensure you have credits/quota on your API accounts

**Video generation fails?**
- Check the logs for specific error messages
- Ensure you have write permissions in the `output/` directory
- For production, integrate actual video generation APIs (see README)

## Next Steps

- Read the full README.md for detailed documentation
- Check examples/example_usage.py for more examples
- Customize config/config.yaml for your needs
- Integrate with actual video generation APIs for production use

