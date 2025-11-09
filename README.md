# Smart AI Video Generation System

An advanced AI-powered video generation tool that creates cinematic videos, anime episodes, and multimedia content with integrated graphics, sound, and intelligent story planning.

## Features

- **ChatGPT-Style Chat Interface**: Easy conversational interface for inputting instructions
- **Intelligent Brain System**: Advanced reasoning and planning capabilities for story arcs
- **Cinematic Video Generation**: Creates high-quality videos from text instructions
- **Full Episode Creation**: Generates 30-40 minute anime episodes with complete story arcs
- **Multi-Modal Generation**: 
  - Video generation
  - Image/graphics generation
  - Audio/sound generation
  - Story/script generation
- **Realistic Output**: Produces realistic and coherent content
- **ChatGPT Integration**: Uses ChatGPT for instruction parsing, refinement, and conversation

## Architecture

- `brain/`: Core reasoning and planning system
- `chat/`: ChatGPT-style conversational interface
- `generators/`: Video, image, and audio generation modules
- `orchestrator/`: Main coordination system
- `api/`: User interface and API endpoints
- `config/`: Configuration management

## Setup

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Configure API keys:**
   - Copy `.env.example` to `.env` (if available) or create a `.env` file
   - Add your API keys:
     ```
     OPENAI_API_KEY=your_key_here
     ANTHROPIC_API_KEY=your_key_here
     STABILITY_API_KEY=your_key_here
     ELEVENLABS_API_KEY=your_key_here
     ```

3. **Run the system:**

   **Chat Mode (Recommended - Easy ChatGPT-style interface):**
   ```bash
   python main.py --mode chat
   ```
   Then just chat naturally about what video you want to create!

   **CLI Mode:**
   ```bash
   python main.py --mode cli --instruction "Create a 30-minute anime episode about a hero's journey" --style anime --duration 30
   ```

   **API Server Mode:**
   ```bash
   python main.py --mode api --port 8000
   ```
   
   Then access the API at `http://localhost:8000`

## Architecture Overview

The system consists of several key components:

### Brain System (`brain/`)
- **ReasoningEngine**: Core AI reasoning and decision-making
- **StoryPlanner**: Creates story arcs and episode structures
- **ScenePlanner**: Plans individual scenes with detailed specifications

### Generators (`generators/`)
- **VideoGenerator**: Creates video segments and composes final videos
- **ImageGenerator**: Generates images, backgrounds, and graphics
- **AudioGenerator**: Creates voice, music, and sound effects

### Orchestrator (`orchestrator/`)
- **VideoOrchestrator**: Coordinates all components to generate complete videos

### API (`api/`)
- RESTful API for programmatic access
- FastAPI-based web interface

## Usage

### Chat Interface (Easiest Way!)

Start the interactive chat:
```bash
python main.py --mode chat
```

Then just chat naturally:
```
You: I want to create an anime episode about a hero discovering magic powers

🤖 Assistant: That sounds exciting! Tell me more about the hero and the story...

You: The hero is a young student who finds an ancient book

🤖 Assistant: Great! What kind of magic powers should they discover?...

You: generate
```

The system will extract all your requirements and generate the video!

### Python API

```python
from orchestrator.video_orchestrator import VideoOrchestrator

# Initialize orchestrator
orchestrator = VideoOrchestrator()

# Generate a full episode
video = orchestrator.generate_video(
    instruction="Create a 30-minute anime episode about a hero's journey",
    style="anime",
    duration_minutes=30
)

# Generate a short video
short_video = orchestrator.generate_short_video(
    instruction="A cinematic shot of a futuristic city",
    duration_seconds=30,
    style="cinematic"
)
```

### Chat Interface (Programmatic)

```python
from chat.chat_interface import ChatInterface

chat = ChatInterface()

# Chat naturally
response = chat.chat("I want to create a video about space exploration")
print(response)

# Continue conversation
response = chat.chat("Make it cinematic style, 5 minutes long")
print(response)

# Extract instructions when ready
instructions = chat.extract_video_instructions()
print(instructions)
```

### REST API

Start the API server:
```bash
python main.py --mode api
```

Then make requests:

**Chat Interface:**
```bash
# Chat with the AI
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "I want to create an anime episode about magic"}'

# Generate video from conversation
curl -X POST "http://localhost:8000/api/v1/chat/generate"

# Clear conversation
curl -X POST "http://localhost:8000/api/v1/chat/clear"
```

**Direct Generation:**
```bash
# Generate a video
curl -X POST "http://localhost:8000/api/v1/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "instruction": "Create a 30-minute anime episode",
    "style": "anime",
    "duration_minutes": 30
  }'

# Generate a short video
curl -X POST "http://localhost:8000/api/v1/generate/short" \
  -H "Content-Type: application/json" \
  -d '{
    "instruction": "A cinematic cityscape",
    "duration_seconds": 30,
    "style": "cinematic"
  }'
```

## Features

### Intelligent Planning
- **ChatGPT-Powered Parsing**: Uses ChatGPT to understand and refine instructions
- **Conversational Interface**: Chat naturally to describe your video ideas
- **Story Arc Generation**: Creates complete 30-40 minute episode structures
- **Scene Breakdown**: Automatically breaks stories into production-ready scenes
- **Creative Decision Making**: AI-powered choices for visuals, pacing, and style

### Multi-Modal Generation
- **Video**: Generates video segments and composes full episodes
- **Images**: Creates backgrounds, characters, and graphics
- **Audio**: Generates voice, music, and sound effects
- **Compositing**: Seamlessly combines all elements

### Styles Supported
- **Anime**: Japanese animation style
- **Cinematic**: Film-like quality
- **Realistic**: Photorealistic content

## Current Limitations & Future Enhancements

**Note**: This is a foundation system. For production use, you'll need to:

1. **Integrate actual video generation APIs:**
   - Runway Gen-2
   - Pika Labs
   - OpenAI Sora (when available)
   - Stable Video Diffusion

2. **Enhance audio generation:**
   - MusicLM for music
   - Better TTS models
   - Sound effect libraries

3. **Improve image generation:**
   - Stable Diffusion XL
   - Midjourney API
   - Character consistency models

4. **Add advanced features:**
   - Character consistency across scenes
   - Lip-sync for dialogue
   - Advanced transitions
   - Quality optimization

## Output

Generated videos are saved to `./output/videos/`
Images are saved to `./output/images/`
Audio files are saved to `./output/audio/`

