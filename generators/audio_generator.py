"""
Audio generation module for creating sound effects, music, and voiceovers.
"""

import os
from typing import List, Dict, Any, Optional
from pathlib import Path
from loguru import logger
import numpy as np
from pydub import AudioSegment
from pydub.generators import Sine, WhiteNoise
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class AudioGenerator:
    """
    Generates audio including music, sound effects, and voice synthesis.
    """
    
    def __init__(self):
        """Initialize the audio generator."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.output_dir = Path("./output/audio")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.sample_rate = 44100
        
    def generate_voice(self, text: str, voice: str = "alloy", 
                      model: str = "tts-1-hd") -> Optional[str]:
        """
        Generate speech from text using text-to-speech.
        
        Args:
            text: Text to convert to speech
            voice: Voice to use (alloy, echo, fable, onyx, nova, shimmer)
            model: TTS model (tts-1, tts-1-hd)
            
        Returns:
            Path to generated audio file
        """
        logger.info(f"Generating voice: {text[:50]}...")
        
        try:
            response = self.client.audio.speech.create(
                model=model,
                voice=voice,
                input=text
            )
            
            output_path = self.output_dir / f"voice_{hash(text) % 10000}.mp3"
            response.stream_to_file(str(output_path))
            
            logger.info(f"Generated voice: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Error generating voice: {e}")
            return None
    
    def generate_background_music(self, mood: str, duration_seconds: int = 30,
                                  style: str = "cinematic") -> Optional[str]:
        """
        Generate background music.
        
        Args:
            mood: Emotional mood (epic, calm, tense, joyful, etc.)
            duration_seconds: Duration of music
            style: Music style (cinematic, anime, orchestral, etc.)
            
        Returns:
            Path to generated music file
        """
        logger.info(f"Generating {mood} background music ({duration_seconds}s)")
        
        # Note: This is a placeholder. In production, integrate with:
        # - MusicLM (Google)
        # - Mubert API
        # - AIVA
        # - Suno AI API
        
        # For now, generate a simple placeholder
        return self._generate_placeholder_music(mood, duration_seconds, style)
    
    def generate_sound_effect(self, effect_type: str, duration_seconds: float = 1.0) -> Optional[str]:
        """
        Generate a sound effect.
        
        Args:
            effect_type: Type of sound effect (footsteps, explosion, door, etc.)
            duration_seconds: Duration of the effect
            
        Returns:
            Path to generated sound effect file
        """
        logger.info(f"Generating sound effect: {effect_type}")
        
        # Note: In production, integrate with:
        # - Freesound API
        # - AudioCraft (Meta)
        # - Sound effect generation models
        
        return self._generate_placeholder_sound_effect(effect_type, duration_seconds)
    
    def mix_audio_tracks(self, tracks: List[Dict[str, Any]], 
                        output_path: Optional[str] = None) -> Optional[str]:
        """
        Mix multiple audio tracks together.
        
        Args:
            tracks: List of track dictionaries with 'path' and 'volume' keys
            output_path: Optional output path
            
        Returns:
            Path to mixed audio file
        """
        try:
            if not tracks:
                logger.error("No tracks provided for mixing")
                return None
            
            base_audio = None
            for track_info in tracks:
                track_path = track_info.get('path')
                volume = track_info.get('volume', 0.0)  # dB adjustment
                
                if not Path(track_path).exists():
                    logger.warning(f"Track not found: {track_path}")
                    continue
                
                track = AudioSegment.from_file(track_path)
                track = track + volume  # Adjust volume
                
                if base_audio is None:
                    base_audio = track
                else:
                    # Mix tracks
                    base_audio = base_audio.overlay(track)
            
            if base_audio is None:
                logger.error("No valid tracks to mix")
                return None
            
            if output_path is None:
                output_path = str(self.output_dir / "mixed_audio.wav")
            
            base_audio.export(output_path, format="wav")
            logger.info(f"Mixed {len(tracks)} audio tracks: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error mixing audio tracks: {e}")
            return None
    
    def add_silence(self, audio_path: str, duration_seconds: float, 
                   position: str = "end") -> Optional[str]:
        """
        Add silence to an audio file.
        
        Args:
            audio_path: Path to audio file
            duration_seconds: Duration of silence to add
            position: Where to add silence ("start", "end", "middle")
            
        Returns:
            Path to modified audio file
        """
        try:
            audio = AudioSegment.from_file(audio_path)
            silence = AudioSegment.silent(duration=int(duration_seconds * 1000))
            
            if position == "start":
                audio = silence + audio
            elif position == "end":
                audio = audio + silence
            elif position == "middle":
                mid_point = len(audio) // 2
                audio = audio[:mid_point] + silence + audio[mid_point:]
            
            output_path = str(Path(audio_path).with_name(f"{Path(audio_path).stem}_silence.wav"))
            audio.export(output_path, format="wav")
            
            return output_path
            
        except Exception as e:
            logger.error(f"Error adding silence: {e}")
            return None
    
    def _generate_placeholder_music(self, mood: str, duration_seconds: int, style: str) -> str:
        """Generate placeholder music (simple tone)."""
        # Create a simple tone based on mood
        frequencies = {
            "epic": 440,
            "calm": 220,
            "tense": 330,
            "joyful": 523,
            "sad": 196
        }
        
        freq = frequencies.get(mood.lower(), 440)
        tone = Sine(freq).to_audio_segment(duration=duration_seconds * 1000)
        
        output_path = self.output_dir / f"music_{mood}_{duration_seconds}s.wav"
        tone.export(str(output_path), format="wav")
        
        return str(output_path)
    
    def _generate_placeholder_sound_effect(self, effect_type: str, duration_seconds: float) -> str:
        """Generate placeholder sound effect."""
        # Create simple noise-based effect
        noise = WhiteNoise().to_audio_segment(duration=int(duration_seconds * 1000))
        noise = noise - 20  # Reduce volume
        
        output_path = self.output_dir / f"sfx_{effect_type}_{duration_seconds}s.wav"
        noise.export(str(output_path), format="wav")
        
        return str(output_path)

