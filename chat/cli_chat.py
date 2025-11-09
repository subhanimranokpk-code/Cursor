"""
Command-line chat interface for conversational video generation.
"""

import sys
from typing import Optional
from loguru import logger
from chat.chat_interface import ChatInterface
from orchestrator.video_orchestrator import VideoOrchestrator


class CLIChat:
    """
    Interactive command-line chat interface similar to ChatGPT.
    """
    
    def __init__(self):
        """Initialize the CLI chat interface."""
        self.chat = ChatInterface()
        self.orchestrator = VideoOrchestrator()
        self.generating = False
    
    def start(self):
        """Start the interactive chat session."""
        print("=" * 60)
        print("🎬 AI Video Generation System - Chat Interface")
        print("=" * 60)
        print("\nHi! I'm your AI video generation assistant.")
        print("Tell me what kind of video you'd like to create, and I'll help you refine it!")
        print("\nCommands:")
        print("  - Type your message and press Enter to chat")
        print("  - Type 'generate' when ready to create the video")
        print("  - Type 'summary' to see conversation summary")
        print("  - Type 'suggest' for improvement suggestions")
        print("  - Type 'clear' to start a new conversation")
        print("  - Type 'quit' or 'exit' to leave")
        print("=" * 60)
        print()
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("\n👋 Goodbye! Happy video creating!")
                    break
                
                elif user_input.lower() == 'clear':
                    self.chat.clear_conversation()
                    print("✅ Conversation cleared. Start fresh!")
                    continue
                
                elif user_input.lower() == 'summary':
                    summary = self.chat.get_conversation_summary()
                    print(f"\n📝 Summary: {summary}")
                    continue
                
                elif user_input.lower() == 'suggest':
                    suggestions = self.chat.suggest_refinements()
                    if suggestions:
                        print("\n💡 Suggestions to improve your video:")
                        for i, suggestion in enumerate(suggestions, 1):
                            print(f"   {i}. {suggestion}")
                    else:
                        print("\n💡 No suggestions at this time.")
                    continue
                
                elif user_input.lower() == 'generate':
                    if self.generating:
                        print("⏳ Video generation already in progress...")
                        continue
                    
                    print("\n🎬 Extracting video generation instructions...")
                    instructions = self.chat.extract_video_instructions()
                    
                    print(f"\n📋 Video Parameters:")
                    print(f"   Style: {instructions.get('style', 'anime')}")
                    if instructions.get('duration_minutes'):
                        print(f"   Duration: {instructions.get('duration_minutes')} minutes")
                    print(f"\n🚀 Starting video generation...")
                    print("   (This may take a while, please be patient)")
                    
                    self.generating = True
                    
                    try:
                        video_path = self.orchestrator.generate_video(
                            instruction=instructions.get('instruction', ''),
                            style=instructions.get('style', 'anime'),
                            duration_minutes=instructions.get('duration_minutes')
                        )
                        
                        if video_path:
                            print(f"\n✅ Video generated successfully!")
                            print(f"📁 Location: {video_path}")
                        else:
                            print("\n❌ Video generation failed. Please try again.")
                    
                    except Exception as e:
                        print(f"\n❌ Error: {str(e)}")
                    
                    finally:
                        self.generating = False
                    
                    continue
                
                # Regular chat message
                print("\n🤖 Assistant: ", end="", flush=True)
                response = self.chat.chat(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                logger.error(f"Error in chat: {e}")
                print(f"\n❌ An error occurred: {str(e)}")


def main():
    """Main entry point for CLI chat."""
    cli_chat = CLIChat()
    cli_chat.start()


if __name__ == "__main__":
    main()

