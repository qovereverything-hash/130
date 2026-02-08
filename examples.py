"""
Example Usage Scenarios
Demonstrates various ways to use the Emotional Auto-Responder
"""

from emotional_responder import EmotionalResponder
from conversation_manager import ConversationManager
import json

print("=" * 80)
print("EMOTIONAL AUTO-RESPONDER - USAGE EXAMPLES")
print("=" * 80)

# ============================================================================
# EXAMPLE 1: Basic Single Response
# ============================================================================
print("\n[EXAMPLE 1] Basic Single Response")
print("-" * 80)

responder = EmotionalResponder()
message = "I just found out my flight got cancelled and I'm so frustrated!"
result = responder.generate_response(message)

print(f"Input: {result['original_message']}")
print(f"Detected Emotion: {result['emotion']}")
print(f"Sentiment Score: {result['polarity']:.2f}")
print(f"Confidence: {result['confidence']}")
print(f"\nGenerated Response:\n→ {result['response']}")

# ============================================================================
# EXAMPLE 2: Batch Processing Multiple Messages
# ============================================================================
print("\n\n[EXAMPLE 2] Batch Processing")
print("-" * 80)

messages = [
    "I got the promotion! I cant believe it!",
    "My dog is sick and I dont know what to do",
    "Can you help me with this problem?",
    "I'm terrified about giving my presentation tomorrow"
]

results = responder.batch_respond(messages)

for i, result in enumerate(results, 1):
    print(f"\nMessage {i}:")
    print(f"  📨 Input: {result['original_message'][:50]}...")
    print(f"  😊 Emotion: {result['emotion'].upper()}")
    print(f"  💬 Response: {result['response'][:70]}...")

# ============================================================================
# EXAMPLE 3: Conversation Management with History
# ============================================================================
print("\n\n[EXAMPLE 3] Multi-Turn Conversation")
print("-" * 80)

manager = ConversationManager("Sarah")

conversation_flow = [
    "Hey, I've been having a really rough week at work",
    "My boss keeps criticizing my work and I feel so demotivated",
    "Actually, I got some positive feedback from a colleague today",
    "That really helped me feel better about myself"
]

for msg in conversation_flow:
    result = manager.add_user_message(msg)
    print(f"\n👤 Sarah: {msg}")
    print(f"🤖 Assistant: {result['response']}")

print("\n\n📊 Conversation Summary:")
summary = manager.get_conversation_summary()
print(f"  Total Messages: {summary['message_count']}")
print(f"  Primary Emotion: {summary['primary_emotion']}")
print(f"  Average Sentiment: {summary['average_sentiment']:.2f}")
print(f"  Emotion Distribution: {summary['emotion_distribution']}")

# ============================================================================
# EXAMPLE 4: Sentiment Analysis Only
# ============================================================================
print("\n\n[EXAMPLE 4] Sentiment Analysis Only")
print("-" * 80)

test_sentences = [
    "I absolutely love this product!",
    "This is the worst experience ever",
    "It was okay, nothing special",
    "I cant wait to see you tomorrow!",
    "This problem is making me anxious"
]

print(f"{'Message':<40} {'Emotion':<20} {'Polarity':<10}")
print("-" * 70)

for sentence in test_sentences:
    polarity, emotion = responder.analyze_sentiment(sentence)
    print(f"{sentence:<40} {emotion:<20} {polarity:>8.2f}")

# ============================================================================
# EXAMPLE 5: Custom Response Context
# ============================================================================
print("\n\n[EXAMPLE 5] Custom Response with Context")
print("-" * 80)

message = "I'm stressed about my project deadline"
custom_context = "\n\nBy the way, remember to take breaks and stay hydrated! 💧"

result = responder.generate_response(message, custom_context)

print(f"Original Message: {message}")
print(f"Emotion Detected: {result['emotion']}")
print(f"\nResponse with Context:\n{result['response']}")

# ============================================================================
# EXAMPLE 6: Real Conversation Scenario
# ============================================================================
print("\n\n[EXAMPLE 6] Real-World Support Conversation")
print("-" * 80)

support_manager = ConversationManager("Jordan")

support_scenario = [
    "Hi, I'm having trouble with my account",
    "I cant log in and I've forgotten my password",
    "That's frustrating! I've been locked out for two days",
    "Thank you for your help, I'm back in now!",
    "You've been really helpful today"
]

print("CUSTOMER SUPPORT SIMULATION\n")

for message in support_scenario:
    result = support_manager.add_user_message(message)
    print(f"👤 Customer: {message}")
    print(f"💬 Support Bot: {result['response']}\n")

# ============================================================================
# EXAMPLE 7: Emotional Intelligence Demonstration
# ============================================================================
print("\n[EXAMPLE 7] Emotional Intelligence Features")
print("-" * 80)

special_cases = {
    "Sarcasm": "Oh great, another meeting! 🙄",
    "Mixed Emotions": "I'm happy with my promotion but sad I'm leaving my team",
    "Uncertainty": "I'm not sure how I feel about this",
    "Exclamation": "WHAT?! ARE YOU SERIOUS?! THIS IS AMAZING!!!",
    "Soft Emotion": "I feel a bit down today..."
}

for case_type, message in special_cases.items():
    polarity, emotion = responder.analyze_sentiment(message)
    print(f"\n{case_type}:")
    print(f"  Message: {message}")
    print(f"  Emotion: {emotion} (polarity: {polarity:.2f})")

# ============================================================================
# EXAMPLE 8: Export Conversation
# ============================================================================
print("\n\n[EXAMPLE 8] Export Conversation to JSON")
print("-" * 80)

export_manager = ConversationManager("Alex")
export_messages = [
    "Today was great!",
    "I learned something new",
    "Feeling accomplished"
]

for msg in export_messages:
    export_manager.add_user_message(msg)

export_file = "example_conversation.json"
export_manager.export_conversation(export_file)

print(f"✅ Conversation exported to '{export_file}'")
print("Preview:")
with open(export_file, 'r') as f:
    data = json.load(f)
    print(json.dumps(data['summary'], indent=2))

# ============================================================================
print("\n" + "=" * 80)
print("END OF EXAMPLES")
print("=" * 80)
print("\n💡 For more information, see README.md")
