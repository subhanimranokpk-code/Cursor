"""
Video generation module for creating videos from text prompts and images.
"""

import os
import cv2
import numpy as np
from typing import List, Dict, Any, Optional
from pathlib import Path
from loguru import logger
from moviepy.editor import VideoFileClip, ImageClip, concatenate_videoclips, CompositeVideoClip
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class VideoGenerator:
    """
    Generates videos using AI models and compositing techniques.
    Supports multiple video generation backends.
    """
    
    def __init__(self):
        """Initialize the video generator."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.output_dir = Path("./output/videos")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def generate_video_segment(self, prompt: str, duration_seconds: int = 10, 
                              style: str = "anime", resolution: tuple = (1920, 1080)) -> Optional[str]:
        """
        Generate a single video segment from a text prompt.
        
        Args:
            prompt: Text description of the video
            duration_seconds: Duration of the segment
            style: Visual style
            resolution: Output resolution (width, height)
            
        Returns:
            Path to generated video file
        """
        logger.info(f"Generating video segment: {prompt[:50]}...")
        
        # Enhanced prompt with style
        enhanced_prompt = f"{prompt}, {style} style, cinematic, high quality"
        
        try:
            # Note: This uses OpenAI's video generation API when available
            # For now, we'll create a placeholder that can be extended
            # with actual video generation APIs (Runway, Pika, etc.)
            
            # Placeholder: In production, this would call actual video generation API
            video_path = self._generate_placeholder_video(enhanced_prompt, duration_seconds, resolution)
            
            logger.info(f"Generated video segment: {video_path}")
            return video_path
            
        except Exception as e:
            logger.error(f"Error generating video segment: {e}")
            return None
    
    def compose_video_from_images(self, images: List[str], durations: List[float], 
                                  transitions: List[str] = None) -> Optional[str]:
        """
        Compose a video from a sequence of images with transitions.
        
        Args:
            images: List of image file paths
            durations: Duration for each image (seconds)
            transitions: Transition types between images
            
        Returns:
            Path to composed video file
        """
        if not images:
            logger.error("No images provided for video composition")
            return None
        
        if len(durations) != len(images):
            durations = [durations[0]] * len(images) if durations else [3.0] * len(images)
        
        if transitions is None:
            transitions = ["fade"] * (len(images) - 1)
        
        try:
            clips = []
            for i, (img_path, duration) in enumerate(zip(images, durations)):
                if not Path(img_path).exists():
                    logger.warning(f"Image not found: {img_path}")
                    continue
                
                clip = ImageClip(img_path).set_duration(duration)
                clips.append(clip)
            
            if not clips:
                logger.error("No valid clips to compose")
                return None
            
            # Add transitions
            final_clips = []
            for i, clip in enumerate(clips):
                if i > 0 and transitions:
                    transition_type = transitions[i-1] if i-1 < len(transitions) else "fade"
                    if transition_type == "fade":
                        clip = clip.fadein(0.5).fadeout(0.5)
                final_clips.append(clip)
            
            video = concatenate_videoclips(final_clips, method="compose")
            output_path = self.output_dir / f"composed_{len(images)}_clips.mp4"
            
            video.write_videofile(
                str(output_path),
                fps=24,
                codec='libx264',
                audio_codec='aac'
            )
            
            logger.info(f"Composed video from {len(images)} images: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Error composing video: {e}")
            return None
    
    def add_audio_to_video(self, video_path: str, audio_path: str, output_path: Optional[str] = None) -> Optional[str]:
        """
        Add audio track to a video.
        
        Args:
            video_path: Path to video file
            audio_path: Path to audio file
            output_path: Optional output path
            
        Returns:
            Path to video with audio
        """
        try:
            video = VideoFileClip(video_path)
            audio = VideoFileClip(audio_path).audio if Path(audio_path).exists() else None
            
            if audio:
                video = video.set_audio(audio)
            
            if output_path is None:
                output_path = str(Path(video_path).with_name(f"{Path(video_path).stem}_with_audio.mp4"))
            
            video.write_videofile(
                output_path,
                codec='libx264',
                audio_codec='aac'
            )
            
            logger.info(f"Added audio to video: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error adding audio to video: {e}")
            return None
    
    def concatenate_videos(self, video_paths: List[str], output_path: Optional[str] = None) -> Optional[str]:
        """
        Concatenate multiple video files into one.
        
        Args:
            video_paths: List of video file paths
            output_path: Optional output path
            
        Returns:
            Path to concatenated video
        """
        try:
            clips = [VideoFileClip(path) for path in video_paths if Path(path).exists()]
            
            if not clips:
                logger.error("No valid video clips to concatenate")
                return None
            
            final_video = concatenate_videoclips(clips, method="compose")
            
            if output_path is None:
                output_path = str(self.output_dir / "concatenated_video.mp4")
            
            final_video.write_videofile(
                output_path,
                fps=24,
                codec='libx264',
                audio_codec='aac'
            )
            
            logger.info(f"Concatenated {len(clips)} videos: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error concatenating videos: {e}")
            return None
    
    def _generate_placeholder_video(self, prompt: str, duration_seconds: int, 
                                    resolution: tuple) -> str:
        """
        Generate a placeholder video (to be replaced with actual AI video generation).
        
        In production, this would call:
        - Runway Gen-2 API
        - Pika Labs API
        - OpenAI Sora (when available)
        - Stable Video Diffusion
        """
        # Create a simple placeholder video
        width, height = resolution
        fps = 24
        frames = int(duration_seconds * fps)
        
        # Create a video with text overlay
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        output_path = str(self.output_dir / f"segment_{hash(prompt) % 10000}.mp4")
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        for i in range(frames):
            # Create a frame with gradient background
            frame = np.zeros((height, width, 3), dtype=np.uint8)
            gradient = int(255 * (i / frames))
            frame[:, :] = [gradient // 3, gradient // 2, gradient]
            
            # Add text
            text = prompt[:50] if len(prompt) > 50 else prompt
            cv2.putText(frame, text, (50, height // 2), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            
            out.write(frame)
        
        out.release()
        return output_path

