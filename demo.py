"""
Simple demo script to show the system in action.
Run this after setup to see a quick example.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def demo_chat():
    """Demo the chat interface."""
    print("=" * 60)
    print("🎬 AI Video Generation System - Demo")
    print("=" * 60)
    print()
    
    # Check API key
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your_openai_api_key_here":
        print("❌ Please set your OPENAI_API_KEY in .env file first!")
        print("   Get your key at: https://platform.openai.com/api-keys")
        return
    
    try:
        from chat.chat_interface import ChatInterface
        
        print("Starting chat demo...")
        print("(This will make a few API calls to demonstrate the chat interface)")
        print()
        
        chat = ChatInterface()
        
        # Demo conversation
        messages = [
            "I want to create an anime episode",
            "About a young hero discovering magic powers",
            "Make it 30 minutes long"
        ]
        
        for msg in messages:
            print(f"👤 You: {msg}")
            response = chat.chat(msg)
            print(f"🤖 Assistant: {response}")
            print()
        
        # Get summary
        print("=" * 60)
        summary = chat.get_conversation_summary()
        print(f"📝 Conversation Summary: {summary}")
        print()
        
        # Extract instructions
        print("=" * 60)
        print("Extracting video generation instructions...")
        instructions = chat.extract_video_instructions()
        
        print(f"\n📋 Extracted Instructions:")
        print(f"   Style: {instructions.get('style', 'anime')}")
        print(f"   Duration: {instructions.get('duration_minutes', 'Not specified')} minutes")
        print()
        
        print("=" * 60)
        print("✅ Demo complete!")
        print()
        print("To actually generate a video, run:")
        print("  python main.py --mode chat")
        print("  Then type 'generate' when ready")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nMake sure you've:")
        print("1. Run setup.sh or setup.bat")
        print("2. Set your OPENAI_API_KEY in .env file")
        print("3. Installed all dependencies: pip install -r requirements.txt")

if __name__ == "__main__":
    demo_chat()

