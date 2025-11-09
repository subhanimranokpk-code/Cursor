"""
Intelligent instruction parser that uses ChatGPT to understand and refine video generation requests.
"""

import os
from typing import Dict, Any, Optional
from loguru import logger
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class InstructionParser:
    """
    Uses ChatGPT to parse and understand natural language video generation instructions.
    """
    
    def __init__(self, model: str = "gpt-4-turbo-preview"):
        """Initialize the instruction parser."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model
    
    def parse_instruction(self, instruction: str) -> Dict[str, Any]:
        """
        Parse a natural language instruction into structured video generation parameters.
        
        Args:
            instruction: Natural language instruction
            
        Returns:
            Structured parameters dictionary
        """
        prompt = f"""Parse this video generation instruction and extract all relevant parameters:

"{instruction}"

Extract and provide:
1. Main theme/story (detailed description)
2. Style: anime, cinematic, or realistic
3. Duration: in minutes (for episodes) or seconds (for shorts)
4. Key visual elements
5. Characters (if any)
6. Setting/environment
7. Mood/tone
8. Special requirements

Respond in a structured format that can be easily parsed."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert at parsing creative video generation requests."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=1000
            )
            
            parsed_text = response.choices[0].message.content
            structured = self._structure_parsed_data(parsed_text, instruction)
            
            logger.info(f"Parsed instruction: {instruction[:50]}...")
            return structured
            
        except Exception as e:
            logger.error(f"Error parsing instruction: {e}")
            return {
                "instruction": instruction,
                "style": "anime",
                "duration_minutes": None
            }
    
    def refine_instruction(self, instruction: str, context: Optional[str] = None) -> str:
        """
        Use ChatGPT to refine and expand an instruction.
        
        Args:
            instruction: Original instruction
            context: Optional context
            
        Returns:
            Refined instruction
        """
        prompt = f"""Refine and expand this video generation instruction to be more detailed and production-ready:

Original: "{instruction}"
{f"Context: {context}" if context else ""}

Make it:
- More specific and detailed
- Include visual and audio requirements
- Add pacing and style notes
- Keep the core idea intact"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a creative director refining video production briefs."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=500
            )
            
            refined = response.choices[0].message.content
            logger.info("Refined instruction using ChatGPT")
            return refined
            
        except Exception as e:
            logger.error(f"Error refining instruction: {e}")
            return instruction
    
    def _structure_parsed_data(self, parsed_text: str, original_instruction: str) -> Dict[str, Any]:
        """Structure the parsed data into a dictionary."""
        import re
        
        result = {
            "instruction": original_instruction,
            "parsed_details": parsed_text,
            "style": "anime",
            "duration_minutes": None,
            "duration_seconds": None,
            "mood": "neutral",
            "characters": [],
            "setting": None
        }
        
        # Extract style
        if "cinematic" in parsed_text.lower():
            result["style"] = "cinematic"
        elif "realistic" in parsed_text.lower():
            result["style"] = "realistic"
        
        # Extract duration
        duration_match = re.search(r'(\d+)\s*(?:min|minute|minutes)', parsed_text.lower())
        if duration_match:
            result["duration_minutes"] = int(duration_match.group(1))
        else:
            seconds_match = re.search(r'(\d+)\s*(?:sec|second|seconds)', parsed_text.lower())
            if seconds_match:
                result["duration_seconds"] = int(seconds_match.group(1))
        
        # Extract mood
        moods = ["epic", "calm", "tense", "joyful", "sad", "mysterious", "dramatic"]
        for mood in moods:
            if mood in parsed_text.lower():
                result["mood"] = mood
                break
        
        return result

