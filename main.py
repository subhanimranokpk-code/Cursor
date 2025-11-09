"""
Main entry point for the AI Video Generation System.
Can be used as CLI or to start the API server.
"""

import argparse
import sys
from loguru import logger
from orchestrator.video_orchestrator import VideoOrchestrator
from api.main_api import create_app
from chat.cli_chat import CLIChat
import uvicorn


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="AI Video Generation System")
    parser.add_argument("--mode", choices=["cli", "api", "chat"], default="chat",
                       help="Run mode: cli for command line, api for web server, chat for interactive chat")
    parser.add_argument("--instruction", type=str,
                       help="Video generation instruction (for CLI mode)")
    parser.add_argument("--style", type=str, default="anime",
                       help="Visual style (anime, cinematic, realistic)")
    parser.add_argument("--duration", type=int,
                       help="Duration in minutes (for episodes) or seconds (for shorts)")
    parser.add_argument("--short", action="store_true",
                       help="Generate a short video (under 1 minute)")
    parser.add_argument("--port", type=int, default=8000,
                       help="Port for API server (for API mode)")
    
    args = parser.parse_args()
    
    if args.mode == "chat":
        # Start interactive chat interface
        logger.info("Starting interactive chat interface...")
        cli_chat = CLIChat()
        cli_chat.start()
    elif args.mode == "api":
        # Start API server
        logger.info("Starting API server...")
        app = create_app()
        uvicorn.run(app, host="0.0.0.0", port=args.port)
    else:
        # CLI mode
        if not args.instruction:
            logger.error("--instruction is required for CLI mode")
            sys.exit(1)
        
        orchestrator = VideoOrchestrator()
        
        if args.short:
            # Generate short video
            duration_seconds = args.duration or 30
            logger.info(f"Generating short video ({duration_seconds}s)...")
            video_path = orchestrator.generate_short_video(
                instruction=args.instruction,
                duration_seconds=duration_seconds,
                style=args.style
            )
        else:
            # Generate full video/episode
            logger.info("Generating video/episode...")
            video_path = orchestrator.generate_video(
                instruction=args.instruction,
                style=args.style,
                duration_minutes=args.duration
            )
        
        if video_path:
            logger.success(f"Video generated successfully: {video_path}")
        else:
            logger.error("Video generation failed")
            sys.exit(1)


if __name__ == "__main__":
    main()

