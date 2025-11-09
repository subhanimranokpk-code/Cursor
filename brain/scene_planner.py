"""
Scene planning module for detailed scene composition and visual planning.
"""

import os
from typing import Dict, List, Any, Optional
from loguru import logger
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class ScenePlanner:
    """
    Plans individual scenes with detailed visual and audio specifications.
    """
    
    def __init__(self):
        """Initialize the scene planner."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4-turbo-preview"
        
    def plan_scene(self, scene_description: str, style: str = "anime", duration_seconds: int = 10) -> Dict[str, Any]:
        """
        Create a detailed plan for a single scene.
        
        Args:
            scene_description: Description of what happens in the scene
            style: Visual style (anime, cinematic, realistic)
            duration_seconds: Target duration
            
        Returns:
            Detailed scene plan
        """
        prompt = f"""Create a detailed production plan for this scene:

Scene Description: {scene_description}
Style: {style}
Duration: {duration_seconds} seconds

Provide:
1. Shot list with camera angles and movements
2. Visual composition details
3. Lighting and color palette
4. Character positions and movements
5. Background/environment details
6. Special effects needed
7. Audio requirements (dialogue, music, sound effects)
8. Timing breakdown (what happens when)
9. Transition style to next scene

Make it production-ready and detailed."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": f"You are a professional {style} director and cinematographer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            scene_plan = response.choices[0].message.content
            logger.info(f"Planned scene: {scene_description[:50]}...")
            
            return {
                "scene_plan": scene_plan,
                "description": scene_description,
                "style": style,
                "duration_seconds": duration_seconds
            }
        except Exception as e:
            logger.error(f"Error planning scene: {e}")
            return {"error": str(e)}
    
    def generate_shot_list(self, scene_plan: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generate a detailed shot list from a scene plan.
        
        Args:
            scene_plan: The scene plan
            
        Returns:
            List of shots with specifications
        """
        prompt = f"""Convert this scene plan into a detailed shot list:

{scene_plan.get('scene_plan', '')}

For each shot, specify:
1. Shot number
2. Shot type (wide, medium, close-up, etc.)
3. Camera angle
4. Camera movement (static, pan, dolly, etc.)
5. Duration
6. Subject/focus
7. Visual description
8. Audio sync points"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a professional cinematographer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.6,
                max_tokens=2000
            )
            
            shot_list_text = response.choices[0].message.content
            shots = self._parse_shots(shot_list_text)
            logger.info(f"Generated {len(shots)} shots")
            
            return shots
        except Exception as e:
            logger.error(f"Error generating shot list: {e}")
            return []
    
    def optimize_scene_flow(self, scenes: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Optimize the flow and pacing between scenes.
        
        Args:
            scenes: List of scene plans
            
        Returns:
            Optimized scene list with transitions
        """
        scenes_text = "\n\n".join([f"Scene {i+1}: {s.get('description', '')}" for i, s in enumerate(scenes)])
        
        prompt = f"""Optimize the flow and pacing of these scenes:

{scenes_text}

Suggest:
1. Transition types between scenes
2. Pacing adjustments
3. Visual continuity
4. Audio bridges
5. Any scene reordering if needed"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert film editor."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            optimization = response.choices[0].message.content
            logger.info("Optimized scene flow")
            
            # Apply optimizations to scenes
            for i, scene in enumerate(scenes):
                scene["flow_optimization"] = optimization
                if i < len(scenes) - 1:
                    scene["transition"] = "fade"  # Default, would be determined by AI
            
            return scenes
        except Exception as e:
            logger.error(f"Error optimizing scene flow: {e}")
            return scenes
    
    def _parse_shots(self, shot_list_text: str) -> List[Dict[str, Any]]:
        """Parse shot list text into structured format."""
        shots = []
        lines = shot_list_text.split('\n')
        current_shot = {}
        
        for line in lines:
            if 'Shot' in line and any(char.isdigit() for char in line):
                if current_shot:
                    shots.append(current_shot)
                current_shot = {"raw_text": line}
            elif current_shot:
                current_shot["raw_text"] = current_shot.get("raw_text", "") + "\n" + line
        
        if current_shot:
            shots.append(current_shot)
        
        return shots

