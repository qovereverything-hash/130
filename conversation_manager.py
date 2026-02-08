"""
Advanced Conversation Manager
Tracks conversation history and generates contextual emotional responses
"""

from emotional_responder import EmotionalResponder
from datetime import datetime
from typing import List, Dict
import json

class ConversationManager:
    """
    Manages multi-turn conversations with emotional awareness
    """
    
    def __init__(self, user_name: str = "Friend"):
        self.responder = EmotionalResponder()
        self.user_name = user_name
        self.conversation_history: List[Dict] = []
        self.emotional_history: List[str] = []
    
    def add_user_message(self, message: str) -> Dict:
        """
        Process and respond to a user message
        """
        # Analyze sentiment
        result = self.responder.generate_response(message)
        
        # Store in history
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'type': 'user',
            'message': message,
            'emotion': result['emotion'],
            'polarity': result['polarity']
        })
        self.emotional_history.append(result['emotion'])
        
        # Generate response with contextual awareness
        contextual_response = self._enhance_response(result)
        
        self.conversation_history.append({
            'timestamp': datetime.now().isoformat(),
            'type': 'assistant',
            'message': contextual_response['response']
        })
        
        return contextual_response
    
    def _enhance_response(self, analysis: Dict) -> Dict:
        """Enhance response based on conversation history"""
        response = analysis['response']
        
        # Add personalization based on conversation patterns
        if len(self.conversation_history) > 4:
            recent_emotions = self.emotional_history[-3:]
            
            # If user has been consistently negative, add extra support
            if recent_emotions.count('negative_sad') >= 2:
                response += "\n\nI notice you've been going through a tough time. Remember, its okay to feel this way. 💙"
            elif recent_emotions.count('positive_happy') >= 2:
                response += "\n\nYour positive energy is contagious! Keep it up! ✨"
        
        return {**analysis, 'response': response}
    
    def get_conversation_summary(self) -> Dict:
        """Get summary of the conversation"""
        emotions = {}
        for emotion in self.emotional_history:
            emotions[emotion] = emotions.get(emotion, 0) + 1
        
        return {
            'message_count': len([m for m in self.conversation_history if m['type'] == 'user']),
            'emotion_distribution': emotions,
            'primary_emotion': max(emotions, key=emotions.get) if emotions else 'neutral',
            'average_sentiment': sum([m.get('polarity', 0) for m in self.conversation_history if m['type'] == 'user']) / max(1, len([m for m in self.conversation_history if m['type'] == 'user']))
        }
    
    def print_conversation(self):
        """Pretty print the conversation"""
        print(f"\n{'=' * 70}")
        print(f"CONVERSATION WITH {self.user_name.upper()}")
        print(f"{'=' * 70}\n")
        
        for entry in self.conversation_history:
            emoji = "👤" if entry['type'] == 'user' else "🤖"
            label = self.user_name if entry['type'] == 'user' else "Assistant"
            
            print(f"{emoji} {label}:")
            print(f"   {entry['message']}\n")
    
    def export_conversation(self, filename: str):
        """Export conversation to JSON"""
        with open(filename, 'w') as f:
            json.dump({
                'user': self.user_name,
                'conversation': self.conversation_history,
                'summary': self.get_conversation_summary()
            }, f, indent=2)
        print(f"✅ Conversation exported to {filename}")


# Interactive chatbot
def run_interactive_chatbot():
    """Run an interactive emotional responder"""
    print("\n" + "=" * 70)
    print("EMOTIONAL AUTO-RESPONDER - INTERACTIVE MODE")
    print("=" * 70)
    print("Type 'quit' to exit | 'summary' to see conversation summary\n")
    
    user_name = input("What's your name? ").strip() or "Friend"
    manager = ConversationManager(user_name)
    
    while True:
        try:
            message = input(f"\n{user_name}: ").strip()
            
            if not message:
                continue
            elif message.lower() == 'quit':
                print("\n👋 Take care! Remember, you're doing great. 💪")
                manager.print_conversation()
                break
            elif message.lower() == 'summary':
                summary = manager.get_conversation_summary()
                print("\n📊 CONVERSATION SUMMARY:")
                print(f"   Messages: {summary['message_count']}")
                print(f"   Primary Emotion: {summary['primary_emotion']}")
                print(f"   Average Sentiment: {summary['average_sentiment']:.2f}")
                print(f"   Emotions: {summary['emotion_distribution']}")
                continue
            
            result = manager.add_user_message(message)
            print(f"\n🤖 Assistant: {result['response']}")
            
        except KeyboardInterrupt:
            print("\n\n👋 See you next time!")
            break


if __name__ == "__main__":
    run_interactive_chatbot()
