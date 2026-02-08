"""
Configuration & Customization
Customize responses and behaviors here
"""

# Emotion response templates can be extended here
CUSTOM_RESPONSES = {
    'negative_sad': [
        "I'm really sorry to hear that. That sounds tough. 💙 Do you want to talk about it?",
        "That must be difficult. I'm here if you need anything.",
        "I understand this is hard. You're not alone in this.",
        "That's really rough. How can I help?",
        "I'm sorry you're going through this. 😔",
        # Add your custom responses here
    ],
    'negative_angry': [
        "I can tell you're frustrated. That's completely understandable.",
        "I hear your frustration. Let's work through this together.",
        "Yeah, that would upset anyone too. What can we do about it?",
        "Your anger is valid. Let's figure out a solution.",
        "I get it – that would stress anyone out. 💪",
    ],
    'negative_anxious': [
        "I can sense your concern. Let's break this down together.",
        "That sounds worrisome. What's the main thing on your mind?",
        "Your feelings are valid. We can tackle this step by step.",
        "I understand you're worried. Let's look at this practically.",
        "That's a lot to handle. 🤝 What would help most?",
    ],
    'positive_happy': [
        "That's awesome! I'm genuinely happy for you! 🎉",
        "That's wonderful news! Tell me more about it!",
        "That sounds amazing! You must be thrilled!",
        "I love your energy! This is great! ✨",
        "That's fantastic! 😊 What's next for you?",
    ],
    'positive_grateful': [
        "That's so thoughtful of you. I appreciate it! 🙏",
        "Thank you for that. It really means something.",
        "I'm grateful for you too. That's kind of you to say.",
        "Your appreciation just made my day! 💛",
        "That's genuinely kind. Thank you for the support.",
    ],
    'neutral': [
        "That's interesting! Tell me more.",
        "Got it. How did that make you feel?",
        "Understood. What would you like to do about it?",
        "I see your point. What's important here?",
        "That makes sense. How can I help? 🤔",
    ]
}

# Sentiment keywords for emotion detection
EMOTION_KEYWORDS = {
    'sad': ['sad', 'depressed', 'heartbroken', 'devastated', 'unhappy', 'crying', 'lost', 'alone', 'miserable', 'hopeless'],
    'angry': ['angry', 'furious', 'mad', 'frustrated', 'irritated', 'annoyed', 'hate', 'despise', 'enraged', 'livid'],
    'anxious': ['worried', 'anxious', 'nervous', 'scared', 'frightened', 'concerned', 'stressed', 'panicked', 'uneasy', 'dread'],
    'grateful': ['thank', 'appreciate', 'grateful', 'blessed', 'thankful', 'grateful', 'gratitude'],
    'happy': ['happy', 'excited', 'thrilled', 'amazing', 'wonderful', 'love', 'great', 'awesome', 'fantastic', 'delighted']
}

# API Configuration
API_CONFIG = {
    'HOST': '0.0.0.0',
    'PORT': 5000,
    'DEBUG': True,
    'MAX_MESSAGE_LENGTH': 5000,
    'MAX_BATCH_SIZE': 100
}

# Sentiment thresholds
SENTIMENT_THRESHOLDS = {
    'strong_negative': -0.5,
    'weak_negative': -0.2,
    'weak_positive': 0.2,
    'strong_positive': 0.5
}

# Conversation settings
CONVERSATION_CONFIG = {
    'MAX_HISTORY': 100,
    'ENABLE_PERSONALIZATION': True,
    'TRACK_EMOTIONAL_PATTERNS': True,
    'EXPORT_FORMAT': 'json'  # or 'csv', 'txt'
}

def get_response_template(emotion: str):
    """Get response templates for an emotion"""
    return CUSTOM_RESPONSES.get(emotion, CUSTOM_RESPONSES['neutral'])

def add_custom_response(emotion: str, response: str):
    """Add a custom response to a category"""
    if emotion in CUSTOM_RESPONSES:
        CUSTOM_RESPONSES[emotion].append(response)
        return True
    return False

def get_keywords_for_emotion(emotion: str):
    """Get keywords that trigger an emotion"""
    keyword_map = {
        'negative_sad': EMOTION_KEYWORDS['sad'],
        'negative_angry': EMOTION_KEYWORDS['angry'],
        'negative_anxious': EMOTION_KEYWORDS['anxious'],
        'positive_grateful': EMOTION_KEYWORDS['grateful'],
        'positive_happy': EMOTION_KEYWORDS['happy']
    }
    return keyword_map.get(emotion, [])

# Example of adding custom responses
def setup_custom_responses():
    """Optional: Set up custom responses at startup"""
    # Uncomment and modify to add your custom responses
    # add_custom_response('positive_happy', "You rock! Keep being awesome! 🚀")
    # add_custom_response('negative_sad', "I'm here for you. You're stronger than you think. 💪")
    pass

if __name__ == "__main__":
    print("Configuration Module Loaded")
    print(f"Emotions: {list(CUSTOM_RESPONSES.keys())}")
    print(f"API will run on: {API_CONFIG['HOST']}:{API_CONFIG['PORT']}")
