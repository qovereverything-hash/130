"""
Emotional Auto-Responder System
Generates human-like emotional responses based on message context and sentiment
"""

from textblob import TextBlob
from nltk.tokenize import sent_tokenize
import random
from typing import Tuple, Dict

class EmotionalResponder:
    """
    Analyzes incoming messages and generates emotionally-aware responses
    """
    
    def __init__(self):
        # Response templates for different emotional contexts
        self.response_templates = {
            'negative_sad': [
                "I'm really sorry to hear that. That sounds tough. 💙 Do you want to talk about it?",
                "That must be difficult. I'm here if you need anything.",
                "I understand this is hard. You're not alone in this.",
                "That's really rough. How can I help?",
                "I'm sorry you're going through this. 😔"
            ],
            'negative_angry': [
                "I can tell you're frustrated. That's completely understandable.",
                "I hear your frustration. Let's work through this together.",
                "Yeah, that would upset anyone too. What can we do about it?",
                "Your anger is valid. Let's figure out a solution.",
                "I get it – that would stress anyone out. 💪"
            ],
            'negative_anxious': [
                "I can sense your concern. Let's break this down together.",
                "That sounds worrisome. What's the main thing on your mind?",
                "Your feelings are valid. We can tackle this step by step.",
                "I understand you're worried. Let's look at this practically.",
                "That's a lot to handle. 🤝 What would help most?"
            ],
            'positive_happy': [
                "That's awesome! I'm genuinely happy for you! 🎉",
                "That's wonderful news! Tell me more about it!",
                "That sounds amazing! You must be thrilled!",
                "I love your energy! This is great! ✨",
                "That's fantastic! 😊 What's next for you?"
            ],
            'positive_grateful': [
                "That's so thoughtful of you. I appreciate it! 🙏",
                "Thank you for that. It really means something.",
                "I'm grateful for you too. That's kind of you to say.",
                "Your appreciation just made my day! 💛",
                "That's genuinely kind. Thank you for the support."
            ],
            'neutral': [
                "That's interesting! Tell me more.",
                "Got it. How did that make you feel?",
                "Understood. What would you like to do about it?",
                "I see your point. What's important here?",
                "That makes sense. How can I help? 🤔"
            ]
        }
    
    def analyze_sentiment(self, message: str) -> Tuple[float, str]:
        """
        Analyze the sentiment and emotional tone of a message
        Returns: (polarity, emotion_category)
        Polarity: -1.0 to 1.0 (-1=negative, 0=neutral, 1=positive)
        """
        blob = TextBlob(message.lower())
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Categorize emotion based on keywords and sentiment
        emotion = self._detect_emotion(message, polarity, subjectivity)
        
        return polarity, emotion
    
    def _detect_emotion(self, message: str, polarity: float, subjectivity: float) -> str:
        """Detect specific emotional category from message"""
        message_lower = message.lower()
        
        # Emotional keywords
        sad_keywords = ['sad', 'depressed', 'heartbroken', 'devastated', 'unhappy', 'crying', 'lost', 'alone']
        angry_keywords = ['angry', 'furious', 'mad', 'frustrated', 'irritated', 'annoyed', 'hate', 'despise']
        anxious_keywords = ['worried', 'anxious', 'nervous', 'scared', 'frightened', 'concerned', 'stressed']
        grateful_keywords = ['thank', 'appreciate', 'grateful', 'blessed', 'thankful']
        happy_keywords = ['happy', 'excited', 'thrilled', 'amazing', 'wonderful', 'love', 'great', 'awesome']
        
        # Check for emotional keywords
        if any(keyword in message_lower for keyword in sad_keywords):
            return 'negative_sad'
        elif any(keyword in message_lower for keyword in angry_keywords):
            return 'negative_angry'
        elif any(keyword in message_lower for keyword in anxious_keywords):
            return 'negative_anxious'
        elif any(keyword in message_lower for keyword in grateful_keywords):
            return 'positive_grateful'
        elif any(keyword in message_lower for keyword in happy_keywords):
            return 'positive_happy'
        
        # Fallback to sentiment polarity
        if polarity < -0.3:
            return 'negative_sad'
        elif polarity > 0.3:
            return 'positive_happy'
        else:
            return 'neutral'
    
    def generate_response(self, message: str, custom_context: str = "") -> Dict:
        """
        Generate an emotionally-aware response to a message
        
        Args:
            message: The incoming message
            custom_context: Optional context for more personalized responses
        
        Returns:
            Dictionary with analysis and response
        """
        polarity, emotion = self.analyze_sentiment(message)
        
        # Select response template
        response_category = emotion
        if response_category not in self.response_templates:
            response_category = 'neutral'
        
        response = random.choice(self.response_templates[response_category])
        
        # Add context if provided
        if custom_context:
            response += f"\n{custom_context}"
        
        return {
            'original_message': message,
            'emotion': emotion,
            'polarity': polarity,
            'response': response,
            'confidence': self._calculate_confidence(polarity)
        }
    
    def _calculate_confidence(self, polarity: float) -> str:
        """Calculate confidence level of analysis"""
        abs_polarity = abs(polarity)
        if abs_polarity < 0.2:
            return "Low"
        elif abs_polarity < 0.5:
            return "Medium"
        else:
            return "High"
    
    def batch_respond(self, messages: list) -> list:
        """Generate responses for multiple messages"""
        return [self.generate_response(msg) for msg in messages]


# Example usage
if __name__ == "__main__":
    responder = EmotionalResponder()
    
    # Test messages with different emotional tones
    test_messages = [
        "I'm so sad right now, nothing seems to work out for me",
        "I'm absolutely furious about what happened!",
        "Thank you so much for being there for me",
        "That's amazing news! I'm so excited!",
        "I'm really worried about the future",
        "Just wanted to check in and see how you're doing"
    ]
    
    print("=" * 70)
    print("EMOTIONAL AUTO-RESPONDER SYSTEM")
    print("=" * 70)
    
    for message in test_messages:
        result = responder.generate_response(message)
        print(f"\n📨 Original: {result['original_message']}")
        print(f"😊 Emotion: {result['emotion']}")
        print(f"📊 Sentiment: {result['polarity']:.2f}")
        print(f"💬 Response:\n   {result['response']}")
        print("-" * 70)
