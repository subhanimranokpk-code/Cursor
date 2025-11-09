"""
Core reasoning engine that provides intelligent decision-making
and planning capabilities for video generation.
"""

import os
from typing import Dict, List, Any, Optional
from loguru import logger
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class ReasoningEngine:
    """
    The "brain" of the system - handles reasoning, planning, and decision-making.
    Uses advanced AI models to understand context and make intelligent choices.
    """
    
    def __init__(self, model: str = "gpt-4-turbo-preview"):
        """Initialize the reasoning engine."""
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model
        self.temperature = 0.7
        self.max_tokens = 4000
        
    def analyze_instruction(self, instruction: str) -> Dict[str, Any]:
        """
        Analyze user instruction and extract key information.
        
        Args:
            instruction: User's video generation request
            
        Returns:
            Dictionary with analyzed information
        """
        prompt = f"""Analyze the following video generation request and extract key information:

Instruction: {instruction}

Provide a structured analysis including:
1. Video type (anime, cinematic, realistic, etc.)
2. Estimated duration
3. Main themes and story elements
4. Visual style requirements
5. Audio requirements
6. Complexity level
7. Key scenes or moments

Respond in a structured format."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert video production AI that analyzes creative requests."},
                    {"role": "user", "content": prompt}
                ],
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            analysis = response.choices[0].message.content
            logger.info(f"Analyzed instruction: {instruction[:50]}...")
            
            return {
                "raw_analysis": analysis,
                "instruction": instruction,
                "model_used": self.model
            }
        except Exception as e:
            logger.error(f"Error analyzing instruction: {e}")
            return {"error": str(e), "instruction": instruction}
    
    def plan_story_arc(self, theme: str, duration_minutes: int, style: str = "anime") -> Dict[str, Any]:
        """
        Plan a complete story arc for long-form content (30-40 min episodes).
        
        Args:
            theme: Main theme or story concept
            duration_minutes: Target duration in minutes
            style: Content style (anime, cinematic, etc.)
            
        Returns:
            Structured story arc plan
        """
        prompt = f"""Create a detailed story arc plan for a {duration_minutes}-minute {style} episode.

Theme: {theme}

Plan should include:
1. Three-act structure (Setup, Confrontation, Resolution)
2. Key plot points and beats
3. Character development moments
4. Scene breakdown (with estimated durations)
5. Emotional arc
6. Visual style guide for each act
7. Audio/music requirements

Make it detailed enough to generate a complete, engaging episode."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": f"You are an expert {style} story writer and director."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=4000
            )
            
            story_plan = response.choices[0].message.content
            logger.info(f"Created story arc plan for {duration_minutes}min {style} episode")
            
            return {
                "story_plan": story_plan,
                "theme": theme,
                "duration_minutes": duration_minutes,
                "style": style
            }
        except Exception as e:
            logger.error(f"Error planning story arc: {e}")
            return {"error": str(e)}
    
    def make_creative_decision(self, context: Dict[str, Any], options: List[str]) -> str:
        """
        Make intelligent creative decisions based on context.
        
        Args:
            context: Current context and constraints
            options: Available options to choose from
            
        Returns:
            Selected option with reasoning
        """
        prompt = f"""Given the following context, make the best creative decision:

Context: {context}

Available options:
{chr(10).join(f"- {opt}" for opt in options)}

Choose the best option and explain your reasoning."""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a creative director making artistic decisions."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            decision = response.choices[0].message.content
            logger.info("Made creative decision based on context")
            
            return decision
        except Exception as e:
            logger.error(f"Error making creative decision: {e}")
            return options[0] if options else ""
    
    def optimize_pipeline(self, task: str, constraints: Dict[str, Any]) -> Dict[str, Any]:
        """
        Optimize the generation pipeline for a specific task.
        
        Args:
            task: Description of the generation task
            constraints: Time, quality, resource constraints
            
        Returns:
            Optimized pipeline configuration
        """
        prompt = f"""Optimize a video generation pipeline for the following task:

Task: {task}
Constraints: {constraints}

Provide recommendations for:
1. Parallel vs sequential processing
2. Quality vs speed trade-offs
3. Resource allocation
4. Caching strategies
5. Error handling approach"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a systems optimization expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=2000
            )
            
            optimization = response.choices[0].message.content
            logger.info("Optimized pipeline configuration")
            
            return {
                "optimization_plan": optimization,
                "task": task,
                "constraints": constraints
            }
        except Exception as e:
            logger.error(f"Error optimizing pipeline: {e}")
            return {"error": str(e)}

