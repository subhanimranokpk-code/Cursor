"""
Main orchestrator that coordinates all components to generate complete videos.
"""

import os
from typing import Dict, List, Any, Optional
from pathlib import Path
from loguru import logger
from tqdm import tqdm

from brain.reasoning_engine import ReasoningEngine
from brain.story_planner import StoryPlanner
from brain.scene_planner import ScenePlanner
from generators.video_generator import VideoGenerator
from generators.image_generator import ImageGenerator
from generators.audio_generator import AudioGenerator
from chat.instruction_parser import InstructionParser


class VideoOrchestrator:
    """
    Main orchestrator that coordinates the entire video generation pipeline.
    Uses the brain system to plan and execute video creation.
    """
    
    def __init__(self):
        """Initialize the video orchestrator."""
        self.reasoning_engine = ReasoningEngine()
        self.story_planner = StoryPlanner()
        self.scene_planner = ScenePlanner()
        self.video_generator = VideoGenerator()
        self.image_generator = ImageGenerator()
        self.audio_generator = AudioGenerator()
        self.instruction_parser = InstructionParser()
        
        self.output_dir = Path("./output")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def generate_video(self, instruction: str, style: str = "anime", 
                      duration_minutes: Optional[int] = None) -> Optional[str]:
        """
        Main entry point for video generation.
        
        Args:
            instruction: User's video generation request
            style: Visual style (anime, cinematic, realistic)
            duration_minutes: Target duration (if None, will be estimated)
            
        Returns:
            Path to generated video file
        """
        logger.info(f"Starting video generation: {instruction[:100]}...")
        
        try:
            # Step 0: Parse and refine instruction using ChatGPT
            logger.info("Step 0: Parsing instruction with ChatGPT...")
            parsed_instruction = self.instruction_parser.parse_instruction(instruction)
            refined_instruction = self.instruction_parser.refine_instruction(
                parsed_instruction.get('instruction', instruction)
            )
            
            # Use parsed style and duration if not provided
            if style == "anime" and parsed_instruction.get('style'):
                style = parsed_instruction.get('style')
            if duration_minutes is None and parsed_instruction.get('duration_minutes'):
                duration_minutes = parsed_instruction.get('duration_minutes')
            
            # Use refined instruction for better results
            instruction = refined_instruction
            
            # Step 1: Analyze instruction with reasoning engine
            logger.info("Step 1: Analyzing instruction...")
            analysis = self.reasoning_engine.analyze_instruction(instruction)
            
            if "error" in analysis:
                logger.error("Failed to analyze instruction")
                return None
            
            # Step 2: Determine duration if not provided
            if duration_minutes is None:
                duration_minutes = self._estimate_duration(instruction, analysis)
            
            # Step 3: Plan story arc
            logger.info(f"Step 2: Planning {duration_minutes}-minute story arc...")
            theme = self._extract_theme(instruction, analysis)
            story_arc = self.story_planner.create_episode_structure(
                theme=theme,
                duration_minutes=duration_minutes,
                style=style
            )
            
            if "error" in story_arc:
                logger.error("Failed to plan story arc")
                return None
            
            # Step 4: Break down into scenes
            logger.info("Step 3: Breaking down into scenes...")
            scenes = self.story_planner.break_down_scenes(story_arc.get("episode_structure", ""))
            
            if not scenes:
                logger.error("Failed to break down scenes")
                return None
            
            # Step 5: Generate content for each scene
            logger.info(f"Step 4: Generating content for {len(scenes)} scenes...")
            scene_videos = []
            
            for i, scene in enumerate(tqdm(scenes, desc="Generating scenes")):
                scene_video = self._generate_scene(scene, style, i + 1)
                if scene_video:
                    scene_videos.append(scene_video)
            
            if not scene_videos:
                logger.error("No scenes were successfully generated")
                return None
            
            # Step 6: Compose final video
            logger.info("Step 5: Composing final video...")
            final_video = self.video_generator.concatenate_videos(
                scene_videos,
                output_path=str(self.output_dir / f"final_video_{hash(instruction) % 10000}.mp4")
            )
            
            logger.info(f"Video generation complete: {final_video}")
            return final_video
            
        except Exception as e:
            logger.error(f"Error in video generation pipeline: {e}")
            return None
    
    def generate_short_video(self, instruction: str, duration_seconds: int = 30,
                            style: str = "cinematic") -> Optional[str]:
        """
        Generate a short video (under 1 minute).
        
        Args:
            instruction: Video description
            duration_seconds: Duration in seconds
            style: Visual style
            
        Returns:
            Path to generated video
        """
        logger.info(f"Generating short video ({duration_seconds}s): {instruction[:50]}...")
        
        try:
            # For short videos, use simpler pipeline
            video_path = self.video_generator.generate_video_segment(
                prompt=instruction,
                duration_seconds=duration_seconds,
                style=style
            )
            
            return video_path
            
        except Exception as e:
            logger.error(f"Error generating short video: {e}")
            return None
    
    def _generate_scene(self, scene: Dict[str, Any], style: str, scene_number: int) -> Optional[str]:
        """
        Generate a complete scene with visuals and audio.
        
        Args:
            scene: Scene information
            style: Visual style
            scene_number: Scene number for identification
            
        Returns:
            Path to generated scene video
        """
        try:
            scene_description = scene.get("raw_text", scene.get("description", ""))
            duration_seconds = scene.get("duration_seconds", 10)
            
            # Plan the scene in detail
            scene_plan = self.scene_planner.plan_scene(
                scene_description=scene_description,
                style=style,
                duration_seconds=duration_seconds
            )
            
            # Generate images for the scene
            images = []
            image_prompt = f"{scene_description}, {style} style, cinematic"
            image_path = self.image_generator.generate_image(image_prompt, style)
            if image_path:
                images.append(image_path)
            
            # Generate video segment
            if images:
                video_path = self.video_generator.compose_video_from_images(
                    images=images,
                    durations=[duration_seconds]
                )
            else:
                video_path = self.video_generator.generate_video_segment(
                    prompt=scene_description,
                    duration_seconds=duration_seconds,
                    style=style
                )
            
            if not video_path:
                return None
            
            # Generate audio for the scene
            # Background music
            mood = scene.get("mood", "neutral")
            bg_music = self.audio_generator.generate_background_music(
                mood=mood,
                duration_seconds=duration_seconds,
                style=style
            )
            
            # Add audio to video
            if bg_music:
                final_video = self.video_generator.add_audio_to_video(
                    video_path=video_path,
                    audio_path=bg_music
                )
                if final_video:
                    video_path = final_video
            
            logger.info(f"Generated scene {scene_number}: {video_path}")
            return video_path
            
        except Exception as e:
            logger.error(f"Error generating scene {scene_number}: {e}")
            return None
    
    def _estimate_duration(self, instruction: str, analysis: Dict[str, Any]) -> int:
        """Estimate video duration from instruction."""
        # Simple heuristic: look for duration keywords
        instruction_lower = instruction.lower()
        
        if "30" in instruction or "thirty" in instruction:
            return 30
        elif "40" in instruction or "forty" in instruction:
            return 40
        elif "20" in instruction or "twenty" in instruction:
            return 20
        elif "episode" in instruction_lower or "long" in instruction_lower:
            return 30  # Default for episodes
        else:
            return 5  # Default for short videos
    
    def _extract_theme(self, instruction: str, analysis: Dict[str, Any]) -> str:
        """Extract theme from instruction and analysis."""
        # Use analysis if available, otherwise use instruction
        if "raw_analysis" in analysis:
            # Could parse analysis for theme
            return instruction[:200]  # Use first part of instruction as theme
        return instruction[:200]

