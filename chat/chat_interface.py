"""
ChatGPT-style conversational interface for video generation.
"""

import os
from typing import List, Dict, Any, Optional
from loguru import logger
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class ChatInterface:
    """
    ChatGPT-style conversational interface for collecting and refining video generation instructions.
    """
    
    def __init__(self, model: str = "gpt-4-turbo-preview"):
        """Initialize the chat interface."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        self.system_prompt = """You are a helpful AI assistant specialized in video production and creative storytelling. 
Your role is to help users create amazing videos by:
1. Understanding their vision and requirements
2. Asking clarifying questions when needed
3. Refining and expanding their ideas
4. Providing creative suggestions
5. Summarizing the final video generation instructions clearly

Be conversational, creative, and helpful. When the user is ready to generate a video, 
summarize their requirements clearly."""
        
        # Initialize with system message
        self.conversation_history.append({
            "role": "system",
            "content": self.system_prompt
        })
    
    def chat(self, user_message: str) -> str:
        """
        Send a message and get a response in a conversational manner.
        
        Args:
            user_message: User's message/instruction
            
        Returns:
            AI's response
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        try:
            # Get response from ChatGPT
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.7,
                max_tokens=1000
            )
            
            assistant_message = response.choices[0].message.content
            
            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            logger.info(f"Chat response generated for: {user_message[:50]}...")
            return assistant_message
            
        except Exception as e:
            logger.error(f"Error in chat interface: {e}")
            return f"I apologize, but I encountered an error: {str(e)}"
    
    def extract_video_instructions(self) -> Dict[str, Any]:
        """
        Extract final video generation instructions from the conversation.
        
        Returns:
            Dictionary with video generation parameters
        """
        prompt = """Based on our conversation, extract the video generation requirements:

1. Main instruction/theme
2. Style (anime, cinematic, realistic)
3. Duration (in minutes for episodes, or seconds for shorts)
4. Key elements, characters, scenes
5. Visual style preferences
6. Audio requirements
7. Any special requirements

Format as a clear, structured summary that can be used for video generation."""
        
        try:
            # Create a temporary conversation for extraction
            extraction_messages = self.conversation_history.copy()
            extraction_messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=extraction_messages,
                temperature=0.5,
                max_tokens=1000
            )
            
            extracted_instructions = response.choices[0].message.content
            
            # Parse the instructions
            parsed = self._parse_extracted_instructions(extracted_instructions)
            
            logger.info("Extracted video generation instructions from conversation")
            return parsed
            
        except Exception as e:
            logger.error(f"Error extracting instructions: {e}")
            return {
                "instruction": self._get_last_user_message(),
                "style": "anime",
                "duration_minutes": None
            }
    
    def suggest_refinements(self) -> List[str]:
        """
        Suggest ways to refine or improve the video generation request.
        
        Returns:
            List of suggestions
        """
        prompt = """Based on our conversation, suggest 3-5 specific ways to refine or improve 
the video generation request. Be creative and helpful."""
        
        try:
            messages = self.conversation_history.copy()
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.8,
                max_tokens=500
            )
            
            suggestions_text = response.choices[0].message.content
            suggestions = [s.strip() for s in suggestions_text.split('\n') if s.strip() and not s.strip().startswith('#')]
            
            return suggestions[:5]  # Return up to 5 suggestions
            
        except Exception as e:
            logger.error(f"Error generating suggestions: {e}")
            return []
    
    def clear_conversation(self):
        """Clear the conversation history."""
        self.conversation_history = [{
            "role": "system",
            "content": self.system_prompt
        }]
        logger.info("Conversation history cleared")
    
    def get_conversation_summary(self) -> str:
        """Get a summary of the current conversation."""
        if len(self.conversation_history) <= 1:  # Only system message
            return "No conversation yet. Start by describing what video you'd like to create!"
        
        prompt = """Summarize our conversation about the video generation request in 2-3 sentences."""
        
        try:
            messages = self.conversation_history.copy()
            messages.append({
                "role": "user",
                "content": prompt
            })
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.5,
                max_tokens=200
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            return "Unable to generate summary."
    
    def _parse_extracted_instructions(self, extracted_text: str) -> Dict[str, Any]:
        """Parse extracted instructions into structured format."""
        # Simple parsing - in production, use more sophisticated parsing
        instruction = extracted_text
        
        # Try to extract style
        style = "anime"
        if "cinematic" in extracted_text.lower():
            style = "cinematic"
        elif "realistic" in extracted_text.lower():
            style = "realistic"
        
        # Try to extract duration
        duration_minutes = None
        import re
        duration_match = re.search(r'(\d+)\s*(?:min|minute|minutes)', extracted_text.lower())
        if duration_match:
            duration_minutes = int(duration_match.group(1))
        
        return {
            "instruction": extracted_text,
            "style": style,
            "duration_minutes": duration_minutes,
            "raw_extraction": extracted_text
        }
    
    def _get_last_user_message(self) -> str:
        """Get the last user message from conversation."""
        for msg in reversed(self.conversation_history):
            if msg["role"] == "user":
                return msg["content"]
        return ""

