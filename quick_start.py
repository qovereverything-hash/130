#!/usr/bin/env python3
"""
Quick Start Guide - Emotional Auto-Responder
Get started in 5 minutes!
"""

import sys

def print_welcome():
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║    EMOTIONAL AUTO-RESPONDER - QUICK START                      ║
    ║                                                                ║
    ║    An intelligent system that generates human-like emotional   ║
    ║    responses based on sentiment analysis                       ║
    ╚════════════════════════════════════════════════════════════════╝
    """)

def print_options():
    print("""
    What would you like to do?
    
    1. Run Interactive Chatbot
       → Have a real-time conversation with emotional responses
       
    2. See Examples
       → View various usage scenarios
       
    3. Start API Server
       → Launch REST API server (http://localhost:5000)
       
    4. View Documentation
       → Read README.md for detailed info
       
    5. Exit
    """)

def main():
    print_welcome()
    
    try:
        while True:
            print_options()
            choice = input("Enter your choice (1-5): ").strip()
            
            if choice == '1':
                print("\n🤖 Starting Interactive Chatbot...\n")
                from conversation_manager import run_interactive_chatbot
                run_interactive_chatbot()
                
            elif choice == '2':
                print("\n📚 Running Examples...\n")
                import examples
                
            elif choice == '3':
                print("\n🚀 Starting API Server...\n")
                print("First, install flask:")
                print("  pip install flask flask-cors\n")
                try:
                    from api_server import app
                    print("✅ Server starting on http://localhost:5000")
                    app.run(debug=True, host='0.0.0.0', port=5000)
                except ImportError:
                    print("❌ Please install flask first: pip install flask flask-cors")
                
            elif choice == '4':
                print("\n📖 README.md (Quick Summary)\n")
                print("""
FEATURES:
• Analyzes sentiment and detects emotions
• Generates contextually appropriate responses  
• Supports multi-turn conversations
• Export and analyze patterns
• REST API for integration

INSTALLATION:
  pip install -r requirements.txt
  python -m textblob.download_corpora

USAGE:
  - Interactive: python quick_start.py → choose option 1
  - Basic: from emotional_responder import EmotionalResponder
  - Advanced: from conversation_manager import ConversationManager
  - API: python api_server.py

EMOTIONS DETECTED:
  Positive: happy, grateful
  Negative: sad, angry, anxious
  Neutral: uncertain or factual

For full documentation, see README.md
                """)
                
            elif choice == '5':
                print("\n👋 Thank you for using Emotional Auto-Responder!\n")
                break
                
            else:
                print("❌ Invalid choice. Please enter 1-5.\n")
                
    except KeyboardInterrupt:
        print("\n\n👋 See you later!")
        sys.exit(0)
    except ImportError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease install dependencies:")
        print("  pip install -r requirements.txt")
        print("  python -m textblob.download_corpora")

if __name__ == "__main__":
    main()
