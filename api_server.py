"""
Flask API Server for Emotional Auto-Responder
Provides REST endpoints for response generation
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from emotional_responder import EmotionalResponder
from conversation_manager import ConversationManager
import uuid

app = Flask(__name__)
CORS(app)

# Store active conversations
conversations = {}
responder = EmotionalResponder()

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'Emotional Auto-Responder'})

@app.route('/respond', methods=['POST'])
def respond():
    """
    Generate a response for a message
    
    Request:
        {
            "message": "I'm really sad today"
        }
    
    Response:
        {
            "original_message": "...",
            "emotion": "negative_sad",
            "polarity": -0.87,
            "response": "...",
            "confidence": "High"
        }
    """
    try:
        data = request.json
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        result = responder.generate_response(message)
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze sentiment without generating response
    
    Request:
        {
            "message": "I'm happy!"
        }
    
    Response:
        {
            "emotion": "positive_happy",
            "polarity": 0.95
        }
    """
    try:
        data = request.json
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        polarity, emotion = responder.analyze_sentiment(message)
        return jsonify({
            'emotion': emotion,
            'polarity': polarity
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/conversation/start', methods=['POST'])
def start_conversation():
    """
    Start a new conversation session
    
    Request:
        {
            "user_name": "Alice"
        }
    
    Response:
        {
            "conversation_id": "uuid",
            "user_name": "Alice"
        }
    """
    data = request.json or {}
    user_name = data.get('user_name', 'Friend')
    
    conv_id = str(uuid.uuid4())
    conversations[conv_id] = ConversationManager(user_name)
    
    return jsonify({
        'conversation_id': conv_id,
        'user_name': user_name
    })

@app.route('/conversation/<conversation_id>/message', methods=['POST'])
def send_message(conversation_id):
    """
    Send a message in an existing conversation
    
    Request:
        {
            "message": "I'm feeling great!"
        }
    
    Response:
        {
            "response": "...",
            "emotion": "positive_happy"
        }
    """
    if conversation_id not in conversations:
        return jsonify({'error': 'Conversation not found'}), 404
    
    data = request.json
    message = data.get('message', '').strip()
    
    if not message:
        return jsonify({'error': 'Message is required'}), 400
    
    manager = conversations[conversation_id]
    result = manager.add_user_message(message)
    
    return jsonify({
        'response': result['response'],
        'emotion': result['emotion'],
        'polarity': result['polarity']
    })

@app.route('/conversation/<conversation_id>/summary', methods=['GET'])
def get_summary(conversation_id):
    """Get conversation summary"""
    if conversation_id not in conversations:
        return jsonify({'error': 'Conversation not found'}), 404
    
    manager = conversations[conversation_id]
    return jsonify(manager.get_conversation_summary())

@app.route('/conversation/<conversation_id>/history', methods=['GET'])
def get_history(conversation_id):
    """Get full conversation history"""
    if conversation_id not in conversations:
        return jsonify({'error': 'Conversation not found'}), 404
    
    manager = conversations[conversation_id]
    return jsonify({
        'user': manager.user_name,
        'conversation': manager.conversation_history
    })

@app.route('/conversation/<conversation_id>/end', methods=['POST'])
def end_conversation(conversation_id):
    """End and clean up a conversation"""
    if conversation_id not in conversations:
        return jsonify({'error': 'Conversation not found'}), 404
    
    del conversations[conversation_id]
    return jsonify({'status': 'Conversation ended'})

@app.route('/batch', methods=['POST'])
def batch_respond():
    """
    Process multiple messages at once
    
    Request:
        {
            "messages": [
                "I'm sad",
                "That's great!",
                "I'm worried"
            ]
        }
    
    Response:
        [
            {...response1...},
            {...response2...},
            {...response3...}
        ]
    """
    data = request.json
    messages = data.get('messages', [])
    
    if not messages:
        return jsonify({'error': 'Messages array is required'}), 400
    
    results = responder.batch_respond(messages)
    return jsonify(results)

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("""
    ╔════════════════════════════════════════════════════════════════╗
    ║    EMOTIONAL AUTO-RESPONDER API SERVER                         ║
    ║    Listening on http://localhost:5000                          ║
    ║                                                                ║
    ║    Available Endpoints:                                        ║
    ║    • POST /respond - Generate response for single message      ║
    ║    • POST /analyze - Analyze sentiment only                    ║
    ║    • POST /batch - Process multiple messages                   ║
    ║    • POST /conversation/start - Start conversation             ║
    ║    • POST /conversation/{id}/message - Send message            ║
    ║    • GET /conversation/{id}/summary - Get summary              ║
    ║    • GET /conversation/{id}/history - Get history              ║
    ║    • POST /conversation/{id}/end - End conversation            ║
    ║    • GET /health - Health check                                ║
    ╚════════════════════════════════════════════════════════════════╝
    """)
    app.run(debug=True, host='0.0.0.0', port=5000)
