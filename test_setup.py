"""
Test script to verify the setup is working correctly.
"""

import os
import sys
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    try:
        from brain.reasoning_engine import ReasoningEngine
        from brain.story_planner import StoryPlanner
        from brain.scene_planner import ScenePlanner
        from generators.video_generator import VideoGenerator
        from generators.image_generator import ImageGenerator
        from generators.audio_generator import AudioGenerator
        from chat.chat_interface import ChatInterface
        from chat.instruction_parser import InstructionParser
        from orchestrator.video_orchestrator import VideoOrchestrator
        print("✅ All imports successful!")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_env_file():
    """Test if .env file exists and has API keys."""
    print("\nTesting .env file...")
    env_path = Path(".env")
    if not env_path.exists():
        print("❌ .env file not found!")
        print("   Please create .env file with your API keys")
        return False
    
    from dotenv import load_dotenv
    load_dotenv()
    
    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key or openai_key == "your_openai_api_key_here":
        print("⚠️  Warning: OPENAI_API_KEY not set or using placeholder")
        print("   Please update .env file with your actual API key")
        return False
    
    print("✅ .env file found and OPENAI_API_KEY is set!")
    return True

def test_api_connection():
    """Test if OpenAI API connection works."""
    print("\nTesting OpenAI API connection...")
    try:
        from openai import OpenAI
        from dotenv import load_dotenv
        load_dotenv()
        
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # Simple test call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'test'"}],
            max_tokens=5
        )
        
        print("✅ OpenAI API connection successful!")
        return True
    except Exception as e:
        print(f"❌ OpenAI API connection failed: {e}")
        print("   Please check your API key in .env file")
        return False

def test_directories():
    """Test if output directories exist."""
    print("\nTesting output directories...")
    dirs = ["output", "output/videos", "output/images", "output/audio"]
    all_exist = True
    
    for dir_path in dirs:
        path = Path(dir_path)
        if not path.exists():
            print(f"   Creating {dir_path}...")
            path.mkdir(parents=True, exist_ok=True)
        else:
            print(f"   ✅ {dir_path} exists")
    
    return True

def main():
    """Run all tests."""
    print("=" * 60)
    print("🧪 Testing AI Video Generation System Setup")
    print("=" * 60)
    
    results = []
    
    # Test imports
    results.append(("Imports", test_imports()))
    
    # Test directories
    results.append(("Directories", test_directories()))
    
    # Test .env file
    results.append(("Environment", test_env_file()))
    
    # Test API connection (only if env is set)
    if results[-1][1]:  # If env test passed
        results.append(("API Connection", test_api_connection()))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Summary")
    print("=" * 60)
    
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    all_passed = all(result[1] for result in results)
    
    print("=" * 60)
    if all_passed:
        print("✅ All tests passed! System is ready to use.")
        print("\nRun: python main.py --mode chat")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

