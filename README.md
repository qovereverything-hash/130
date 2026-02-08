# Emotional Auto-Responder System

An intelligent system that analyzes incoming messages and generates **human-like emotional responses** based on sentiment, tone, and context.

## Features

✨ **Emotional Intelligence**
- Detects sentiment (positive, negative, neutral)
- Identifies specific emotions (happy, sad, angry, anxious, grateful)
- Generates contextually appropriate responses

🎯 **Multiple Interaction Modes**
- Standalone response generation
- Interactive chatbot
- Conversation manager with history
- Batch message processing

📊 **Conversation Analytics**
- Tracks emotional patterns
- Provides sentiment analysis
- Generates conversation summaries

## Installation

```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

## Usage

### 1. Basic Response Generation

```python
from emotional_responder import EmotionalResponder

responder = EmotionalResponder()
result = responder.generate_response("I'm really sad today")

print(result['response'])
# Output: "I'm really sorry to hear that. That sounds tough. 💙 Do you want to talk about it?"
```

### 2. Interactive Chatbot

```bash
python conversation_manager.py
```

Then start typing your messages. The bot will respond with emotional awareness.

**Commands:**
- Type anything to chat
- Type `summary` to see conversation analysis
- Type `quit` to exit

### 3. Process Multiple Messages

```python
from emotional_responder import EmotionalResponder

responder = EmotionalResponder()
messages = [
    "I'm so happy today!",
    "I'm worried about everything",
    "Thanks for helping me"
]

responses = responder.batch_respond(messages)
for r in responses:
    print(f"Message: {r['original_message']}")
    print(f"Response: {r['response']}\n")
```

### 4. Conversation Management

```python
from conversation_manager import ConversationManager

manager = ConversationManager("Alice")

# Add messages
manager.add_user_message("I had a terrible day")
manager.add_user_message("But I'm feeling better now")

# View conversation
manager.print_conversation()

# Get insights
summary = manager.get_conversation_summary()
print(summary)

# Export
manager.export_conversation("conversation.json")
```

## Emotional Categories

### Negative Emotions
- **negative_sad**: Sadness, depression, heartbreak
- **negative_angry**: Anger, frustration, irritation
- **negative_anxious**: Worry, anxiety, fear

### Positive Emotions
- **positive_happy**: Joy, excitement, enthusiasm
- **positive_grateful**: Gratitude, appreciation, thankfulness

### Neutral
- **neutral**: Factual or unclear emotional content

## Response Customization

You can modify the `response_templates` dictionary in `EmotionalResponder` to customize responses:

```python
responder.response_templates['positive_happy'].append("Your custom response! 🎉")
```

## API Usage (with Flask)

For web integration:

```python
from flask import Flask, request, jsonify
from emotional_responder import EmotionalResponder

app = Flask(__name__)
responder = EmotionalResponder()

@app.route('/respond', methods=['POST'])
def respond():
    data = request.json
    message = data.get('message', '')
    result = responder.generate_response(message)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
```

## Sentiment Score Interpretation

- **Polarity**: -1.0 to 1.0 (negative to positive)
  - -1.0 to -0.3: Strongly negative
  - -0.3 to 0.3: Neutral
  - 0.3 to 1.0: Positive

- **Confidence**: Low / Medium / High

## Examples

### Input: "I'm so sad and heartbroken"
```
Emotion: negative_sad
Polarity: -0.87
Response: "I'm really sorry to hear that. That sounds tough. 💙 Do you want to talk about it?"
```

### Input: "This is amazing! I got the job!"
```
Emotion: positive_happy
Polarity: 0.92
Response: "That's awesome! I'm genuinely happy for you! 🎉"
```

### Input: "I'm really worried about my exam"
```
Emotion: negative_anxious
Polarity: -0.56
Response: "I can sense your concern. Let's break this down together."
```

## Advanced Features

- **Conversation Memory**: Tracks emotional patterns over time
- **Contextual Responses**: Personalizes based on conversation history
- **Batch Processing**: Handle multiple messages efficiently
- **Export & Analytics**: Export conversations and analyze emotional trends

## Technologies Used

- **TextBlob**: Natural Language Processing & Sentiment Analysis
- **NLTK**: Text tokenization and analysis
- **Python 3.7+**: Core language

## Limitations

- Works best with English text
- Sentiment analysis may not catch sarcasm or complex emotions
- Responses are template-based (not AI-generated)

## Future Enhancements

- [ ] Multiple language support
- [ ] Integration with messaging platforms (Discord, Slack)
- [ ] Machine learning for response generation
- [ ] Voice input/output
- [ ] Emotion visualization

---

**Built with ❤️ for better human communication**
