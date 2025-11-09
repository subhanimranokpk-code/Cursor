"""
Example usage of the AI Video Generation System.
"""

from orchestrator.video_orchestrator import VideoOrchestrator
from loguru import logger


def example_anime_episode():
    """Example: Generate a 30-minute anime episode."""
    logger.info("Example: Generating anime episode...")
    
    orchestrator = VideoOrchestrator()
    
    instruction = """
    Create a 30-minute anime episode about a young hero discovering their magical powers.
    The episode should have:
    - An exciting opening scene
    - Character development moments
    - A climactic battle
    - An emotional resolution
    """
    
    video_path = orchestrator.generate_video(
        instruction=instruction,
        style="anime",
        duration_minutes=30
    )
    
    if video_path:
        logger.success(f"Episode generated: {video_path}")
    else:
        logger.error("Failed to generate episode")


def example_short_video():
    """Example: Generate a short cinematic video."""
    logger.info("Example: Generating short video...")
    
    orchestrator = VideoOrchestrator()
    
    instruction = "A cinematic shot of a futuristic city at sunset with flying cars"
    
    video_path = orchestrator.generate_short_video(
        instruction=instruction,
        duration_seconds=30,
        style="cinematic"
    )
    
    if video_path:
        logger.success(f"Short video generated: {video_path}")
    else:
        logger.error("Failed to generate short video")


def example_realistic_video():
    """Example: Generate a realistic video."""
    logger.info("Example: Generating realistic video...")
    
    orchestrator = VideoOrchestrator()
    
    instruction = "A documentary-style video about ocean life, showing various sea creatures"
    
    video_path = orchestrator.generate_video(
        instruction=instruction,
        style="realistic",
        duration_minutes=5
    )
    
    if video_path:
        logger.success(f"Realistic video generated: {video_path}")
    else:
        logger.error("Failed to generate realistic video")


if __name__ == "__main__":
    # Run examples
    print("=" * 50)
    print("AI Video Generation System - Examples")
    print("=" * 50)
    
    # Uncomment the example you want to run:
    # example_anime_episode()
    # example_short_video()
    # example_realistic_video()
    
    print("\nNote: Uncomment an example function to run it.")
    print("Make sure to set your API keys in .env file first!")

