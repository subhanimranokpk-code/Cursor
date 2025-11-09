"""
Example of using the ChatGPT-style chat interface.
"""

from chat.chat_interface import ChatInterface
from orchestrator.video_orchestrator import VideoOrchestrator
from loguru import logger


def example_chat_conversation():
    """Example of a chat conversation for video generation."""
    logger.info("Example: Chat conversation for video generation")
    
    # Initialize chat and orchestrator
    chat = ChatInterface()
    orchestrator = VideoOrchestrator()
    
    # Simulate a conversation
    print("=" * 60)
    print("Example Chat Conversation")
    print("=" * 60)
    
    # User messages
    messages = [
        "I want to create an anime episode",
        "About a young hero discovering their powers",
        "Make it 30 minutes long",
        "Include a climactic battle scene",
        "The hero should be a student"
    ]
    
    # Chat back and forth
    for user_msg in messages:
        print(f"\n👤 You: {user_msg}")
        response = chat.chat(user_msg)
        print(f"🤖 Assistant: {response}")
    
    # Get suggestions
    print("\n" + "=" * 60)
    print("Getting suggestions...")
    suggestions = chat.suggest_refinements()
    for i, suggestion in enumerate(suggestions, 1):
        print(f"💡 {i}. {suggestion}")
    
    # Extract instructions
    print("\n" + "=" * 60)
    print("Extracting video generation instructions...")
    instructions = chat.extract_video_instructions()
    
    print(f"\n📋 Extracted Instructions:")
    print(f"   Style: {instructions.get('style', 'anime')}")
    print(f"   Duration: {instructions.get('duration_minutes', 'Not specified')} minutes")
    print(f"   Instruction: {instructions.get('instruction', '')[:200]}...")
    
    # Generate video (commented out to avoid actual generation)
    # print("\n" + "=" * 60)
    # print("Generating video...")
    # video_path = orchestrator.generate_video(
    #     instruction=instructions.get('instruction', ''),
    #     style=instructions.get('style', 'anime'),
    #     duration_minutes=instructions.get('duration_minutes')
    # )
    # print(f"✅ Video generated: {video_path}")


def example_instruction_parsing():
    """Example of using instruction parser directly."""
    logger.info("Example: Direct instruction parsing")
    
    from chat.instruction_parser import InstructionParser
    
    parser = InstructionParser()
    
    instruction = "Create a 30-minute anime episode about a hero discovering magic powers"
    
    print("=" * 60)
    print("Instruction Parsing Example")
    print("=" * 60)
    print(f"\nOriginal Instruction: {instruction}")
    
    # Parse instruction
    parsed = parser.parse_instruction(instruction)
    
    print(f"\n📋 Parsed Results:")
    print(f"   Style: {parsed.get('style', 'anime')}")
    print(f"   Duration: {parsed.get('duration_minutes', 'Not specified')} minutes")
    print(f"   Mood: {parsed.get('mood', 'neutral')}")
    
    # Refine instruction
    print("\n" + "=" * 60)
    print("Refining instruction...")
    refined = parser.refine_instruction(instruction)
    
    print(f"\n✨ Refined Instruction:")
    print(refined)


if __name__ == "__main__":
    print("ChatGPT Integration Examples")
    print("=" * 60)
    print("\n1. Chat Conversation Example")
    print("2. Instruction Parsing Example")
    print("\nUncomment the example you want to run:")
    
    # Uncomment to run:
    # example_chat_conversation()
    # example_instruction_parsing()
    
    print("\nNote: Make sure to set your OPENAI_API_KEY in .env file!")

