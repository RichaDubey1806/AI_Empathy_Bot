# app.py
from flask import Flask, render_template, request, jsonify, session
import os
from interactive_bot import InteractiveEmpathyBot

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "ai-empathy-bot-secret-key")

# Initialize bot
bot = InteractiveEmpathyBot()

@app.route('/')
def home():
    return render_template('empathy_bot_standalone.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Process message
        response_data = bot.process_message(user_message)
        
        return jsonify({
            'response': response_data['response'],
            'emotions': response_data['detected_emotions'],
            'is_crisis': response_data['is_crisis']
        })
        
    except Exception as e:
        return jsonify({
            'response': "I'm here for you, but I'm having trouble responding. Please try again."
        }), 500

@app.route('/api/conversation/summary', methods=['GET'])
def get_summary():
    summary = bot.get_conversation_summary()
    return jsonify(summary)

@app.route('/api/conversation/reset', methods=['POST'])
def reset_conversation():
    welcome_message = bot.reset_conversation()
    return jsonify({'response': welcome_message})

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'service': 'AI Empathy Bot'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)