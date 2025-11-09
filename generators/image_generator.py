"""
Image generation module for creating graphics and visual assets.
"""

import os
from typing import List, Dict, Any, Optional
from pathlib import Path
from loguru import logger
from PIL import Image, ImageDraw, ImageFont
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class ImageGenerator:
    """
    Generates images using AI models for backgrounds, characters, and graphics.
    """
    
    def __init__(self):
        """Initialize the image generator."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.output_dir = Path("./output/images")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def generate_image(self, prompt: str, style: str = "anime", 
                      resolution: tuple = (1920, 1080), 
                      model: str = "dall-e-3") -> Optional[str]:
        """
        Generate an image from a text prompt.
        
        Args:
            prompt: Text description of the image
            style: Visual style
            resolution: Output resolution (width, height)
            model: Model to use (dall-e-3, stable-diffusion, etc.)
            
        Returns:
            Path to generated image file
        """
        logger.info(f"Generating image: {prompt[:50]}...")
        
        # Enhance prompt with style
        enhanced_prompt = f"{prompt}, {style} style, cinematic, high quality, detailed"
        
        try:
            if model == "dall-e-3":
                return self._generate_dalle_image(enhanced_prompt, resolution)
            else:
                # Placeholder for other models (Stable Diffusion, Midjourney API, etc.)
                return self._generate_placeholder_image(enhanced_prompt, resolution)
                
        except Exception as e:
            logger.error(f"Error generating image: {e}")
            return None
    
    def generate_character_sheet(self, character_description: str, style: str = "anime") -> Dict[str, str]:
        """
        Generate a character sheet with multiple views.
        
        Args:
            character_description: Description of the character
            style: Visual style
            
        Returns:
            Dictionary with paths to different character views
        """
        views = {
            "front": f"{character_description}, front view, full body, {style} style",
            "side": f"{character_description}, side view, full body, {style} style",
            "close_up": f"{character_description}, close-up portrait, {style} style",
            "action": f"{character_description}, dynamic action pose, {style} style"
        }
        
        character_sheet = {}
        for view_name, prompt in views.items():
            image_path = self.generate_image(prompt, style)
            if image_path:
                character_sheet[view_name] = image_path
        
        logger.info(f"Generated character sheet with {len(character_sheet)} views")
        return character_sheet
    
    def generate_background(self, scene_description: str, style: str = "anime",
                           mood: str = "neutral") -> Optional[str]:
        """
        Generate a background image for a scene.
        
        Args:
            scene_description: Description of the scene/environment
            style: Visual style
            mood: Emotional mood (bright, dark, mysterious, etc.)
            
        Returns:
            Path to generated background image
        """
        prompt = f"{scene_description}, background, environment, {mood} mood, {style} style, no characters, detailed"
        return self.generate_image(prompt, style)
    
    def generate_storyboard_panel(self, shot_description: str, style: str = "anime") -> Optional[str]:
        """
        Generate a storyboard panel for a shot.
        
        Args:
            shot_description: Description of the shot
            style: Visual style
            
        Returns:
            Path to generated storyboard panel
        """
        prompt = f"{shot_description}, storyboard style, {style}, cinematic composition"
        return self.generate_image(prompt, style)
    
    def batch_generate(self, prompts: List[str], style: str = "anime") -> List[Optional[str]]:
        """
        Generate multiple images in batch.
        
        Args:
            prompts: List of image prompts
            style: Visual style
            
        Returns:
            List of image file paths
        """
        results = []
        for prompt in prompts:
            image_path = self.generate_image(prompt, style)
            results.append(image_path)
        
        logger.info(f"Batch generated {len([r for r in results if r])} images")
        return results
    
    def _generate_dalle_image(self, prompt: str, resolution: tuple) -> Optional[str]:
        """Generate image using DALL-E 3."""
        try:
            # DALL-E 3 supports specific sizes
            width, height = resolution
            if width == 1024 and height == 1024:
                size = "1024x1024"
            elif width == 1792 and height == 1024:
                size = "1792x1024"
            elif width == 1024 and height == 1792:
                size = "1024x1792"
            else:
                size = "1024x1024"  # Default
            
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size=size,
                quality="hd",
                n=1
            )
            
            image_url = response.data[0].url
            # Download and save image
            import requests
            img_data = requests.get(image_url).content
            output_path = self.output_dir / f"image_{hash(prompt) % 10000}.png"
            
            with open(output_path, 'wb') as f:
                f.write(img_data)
            
            logger.info(f"Generated DALL-E image: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Error generating DALL-E image: {e}")
            return None
    
    def _generate_placeholder_image(self, prompt: str, resolution: tuple) -> str:
        """Generate a placeholder image (for when API is not available)."""
        width, height = resolution
        image = Image.new('RGB', (width, height), color=(50, 50, 100))
        draw = ImageDraw.Draw(image)
        
        # Add text
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
        except:
            font = ImageFont.load_default()
        
        text = prompt[:100] if len(prompt) > 100 else prompt
        draw.text((50, height // 2), text, fill=(255, 255, 255), font=font)
        
        output_path = self.output_dir / f"placeholder_{hash(prompt) % 10000}.png"
        image.save(output_path)
        
        return str(output_path)

