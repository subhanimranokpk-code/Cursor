"""
Main API interface for the AI Video Generation System.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from loguru import logger
import uvicorn

from orchestrator.video_orchestrator import VideoOrchestrator
from chat.chat_interface import ChatInterface


app = FastAPI(
    title="AI Video Generation System",
    description="Smart AI-powered video generation with reasoning capabilities",
    version="1.0.0"
)

orchestrator = VideoOrchestrator()
chat_interface = ChatInterface()


class VideoRequest(BaseModel):
    """Request model for video generation."""
    instruction: str
    style: Optional[str] = "anime"
    duration_minutes: Optional[int] = None


class ShortVideoRequest(BaseModel):
    """Request model for short video generation."""
    instruction: str
    duration_seconds: int = 30
    style: Optional[str] = "cinematic"


class ChatMessage(BaseModel):
    """Request model for chat messages."""
    message: str


class ChatResponse(BaseModel):
    """Response model for chat messages."""
    response: str
    conversation_summary: Optional[str] = None


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "AI Video Generation System",
        "version": "1.0.0",
        "endpoints": {
            "generate_video": "/api/v1/generate",
            "generate_short": "/api/v1/generate/short",
            "chat": "/api/v1/chat",
            "chat_generate": "/api/v1/chat/generate",
            "health": "/health"
        }
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/api/v1/generate")
async def generate_video(request: VideoRequest):
    """
    Generate a full video from an instruction.
    
    Args:
        request: Video generation request
        
    Returns:
        Path to generated video
    """
    try:
        logger.info(f"Received video generation request: {request.instruction[:50]}...")
        
        video_path = orchestrator.generate_video(
            instruction=request.instruction,
            style=request.style,
            duration_minutes=request.duration_minutes
        )
        
        if not video_path:
            raise HTTPException(status_code=500, detail="Video generation failed")
        
        return {
            "status": "success",
            "video_path": video_path,
            "message": "Video generated successfully"
        }
        
    except Exception as e:
        logger.error(f"Error in video generation API: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/generate/short")
async def generate_short_video(request: ShortVideoRequest):
    """
    Generate a short video (under 1 minute).
    
    Args:
        request: Short video generation request
        
    Returns:
        Path to generated video
    """
    try:
        logger.info(f"Received short video request: {request.instruction[:50]}...")
        
        video_path = orchestrator.generate_short_video(
            instruction=request.instruction,
            duration_seconds=request.duration_seconds,
            style=request.style
        )
        
        if not video_path:
            raise HTTPException(status_code=500, detail="Short video generation failed")
        
        return {
            "status": "success",
            "video_path": video_path,
            "message": "Short video generated successfully"
        }
        
    except Exception as e:
        logger.error(f"Error in short video generation API: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/chat")
async def chat(request: ChatMessage):
    """
    Chat with the AI assistant about video generation.
    
    Args:
        request: Chat message
        
    Returns:
        AI response
    """
    try:
        response = chat_interface.chat(request.message)
        summary = chat_interface.get_conversation_summary()
        
        return ChatResponse(
            response=response,
            conversation_summary=summary
        )
        
    except Exception as e:
        logger.error(f"Error in chat API: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/chat/generate")
async def chat_generate():
    """
    Generate video from the current chat conversation.
    
    Returns:
        Path to generated video
    """
    try:
        logger.info("Extracting instructions from chat conversation...")
        
        instructions = chat_interface.extract_video_instructions()
        
        video_path = orchestrator.generate_video(
            instruction=instructions.get('instruction', ''),
            style=instructions.get('style', 'anime'),
            duration_minutes=instructions.get('duration_minutes')
        )
        
        if not video_path:
            raise HTTPException(status_code=500, detail="Video generation failed")
        
        # Clear conversation after generation
        chat_interface.clear_conversation()
        
        return {
            "status": "success",
            "video_path": video_path,
            "message": "Video generated successfully from chat conversation"
        }
        
    except Exception as e:
        logger.error(f"Error in chat generate API: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/chat/clear")
async def chat_clear():
    """Clear the chat conversation."""
    chat_interface.clear_conversation()
    return {"status": "success", "message": "Conversation cleared"}


def create_app():
    """Create and return the FastAPI app."""
    return app


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

