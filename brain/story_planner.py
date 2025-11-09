"""
Story planning module for creating coherent narratives and story arcs.
"""

import os
from typing import Dict, List, Any
from loguru import logger
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class StoryPlanner:
    """
    Plans and structures stories for video generation.
    Handles story arcs, scene breakdowns, and narrative coherence.
    """
    
    def __init__(self):
        """Initialize the story planner."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4-turbo-preview"
        
    def create_episode_structure(self, theme: str, duration_minutes: int, style: str = "anime") -> Dict[str, Any]:
        """
        Create a complete episode structure with acts, scenes, and beats.
        
        Args:
            theme: Main theme or concept
            duration_minutes: Target duration
            style: Content style
            
        Returns:
            Structured episode plan
        """
        prompt = f"""Create a detailed {duration_minutes}-minute {style} episode structure.

Theme: {theme}

Structure should include:
1. Episode Title
2. Three-Act Structure:
   - Act 1 (Setup): ~{duration_minutes * 0.25} minutes
   - Act 2 (Confrontation): ~{duration_minutes * 0.5} minutes
   - Act 3 (Resolution): ~{duration_minutes * 0.25} minutes
3. Scene-by-scene breakdown with:
   - Scene number
   - Duration (seconds)
   - Visual description
   - Dialogue/action summary
   - Emotional tone
   - Music/sound requirements
4. Character arcs
5. Key visual moments
6. Pacing notes

Format as a detailed, production-ready script outline."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": f"You are an expert {style} screenwriter and storyboard artist."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=4000
            )
            
            structure = response.choices[0].message.content
            logger.info(f"Created episode structure for {duration_minutes}min episode")
            
            return {
                "episode_structure": structure,
                "theme": theme,
                "duration_minutes": duration_minutes,
                "style": style,
                "total_scenes": self._estimate_scene_count(duration_minutes)
            }
        except Exception as e:
            logger.error(f"Error creating episode structure: {e}")
            return {"error": str(e)}
    
    def break_down_scenes(self, story_structure: str) -> List[Dict[str, Any]]:
        """
        Break down story structure into individual scenes with details.
        
        Args:
            story_structure: The full story structure
            
        Returns:
            List of scene dictionaries
        """
        prompt = f"""Break down the following story structure into individual production-ready scenes:

{story_structure}

For each scene, provide:
1. Scene number
2. Duration (seconds)
3. Visual description (detailed)
4. Camera angles/movements
5. Characters present
6. Dialogue (if any)
7. Sound effects needed
8. Music style/tone
9. Transition to next scene

Format as a numbered list of scenes."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a professional storyboard artist and director."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=4000
            )
            
            scenes_text = response.choices[0].message.content
            scenes = self._parse_scenes(scenes_text)
            logger.info(f"Broke down story into {len(scenes)} scenes")
            
            return scenes
        except Exception as e:
            logger.error(f"Error breaking down scenes: {e}")
            return []
    
    def generate_dialogue(self, scene_context: Dict[str, Any], character: str) -> str:
        """
        Generate dialogue for a character in a scene.
        
        Args:
            scene_context: Context of the scene
            character: Character name/description
            
        Returns:
            Generated dialogue
        """
        prompt = f"""Generate natural, engaging dialogue for this scene:

Scene Context: {scene_context}
Character: {character}

Create dialogue that:
- Fits the character's personality
- Advances the plot
- Feels natural and realistic
- Matches the emotional tone
- Is appropriate for the style (anime/cinematic/etc.)"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert dialogue writer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=500
            )
            
            dialogue = response.choices[0].message.content
            return dialogue
        except Exception as e:
            logger.error(f"Error generating dialogue: {e}")
            return ""
    
    def _estimate_scene_count(self, duration_minutes: int) -> int:
        """Estimate number of scenes based on duration."""
        # Average scene length: 30-60 seconds
        avg_scene_seconds = 45
        total_seconds = duration_minutes * 60
        return max(10, int(total_seconds / avg_scene_seconds))
    
    def _parse_scenes(self, scenes_text: str) -> List[Dict[str, Any]]:
        """Parse scene text into structured format."""
        # This is a simplified parser - in production, use more robust parsing
        scenes = []
        lines = scenes_text.split('\n')
        current_scene = {}
        
        for line in lines:
            if 'Scene' in line and any(char.isdigit() for char in line):
                if current_scene:
                    scenes.append(current_scene)
                current_scene = {"raw_text": line}
            elif current_scene:
                current_scene["raw_text"] += "\n" + line
        
        if current_scene:
            scenes.append(current_scene)
        
        return scenes

