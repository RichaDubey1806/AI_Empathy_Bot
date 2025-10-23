from flask import Flask, request, jsonify
import datetime
import random

app = Flask(__name__)

# The entire HTML as a string - no template files needed!
HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>AI Empathy Bot</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 25px;
            text-align: center;
        }
        .header h1 {
            font-size: 2.2em;
            margin-bottom: 8px;
        }
        .chat-container {
            height: 450px;
            overflow-y: auto;
            padding: 20px;
            background: #f8f9fa;
        }
        .message {
            margin-bottom: 15px;
            display: flex;
        }
        .user-message {
            justify-content: flex-end;
        }
        .message-bubble {
            max-width: 70%;
            padding: 12px 18px;
            border-radius: 18px;
            line-height: 1.4;
        }
        .user-bubble {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-bottom-right-radius: 5px;
        }
        .bot-bubble {
            background: white;
            color: #333;
            border: 1px solid #e1e5e9;
            border-bottom-left-radius: 5px;
            box-shadow: 0 1px 2px rgba(0,0,0,0.1);
        }
        .input-container {
            padding: 20px;
            background: white;
            border-top: 1px solid #e1e5e9;
            display: flex;
            gap: 12px;
        }
        #user-input {
            flex: 1;
            padding: 12px 18px;
            border: 2px solid #e1e5e9;
            border-radius: 25px;
            font-size: 16px;
            outline: none;
        }
        #user-input:focus {
            border-color: #4facfe;
        }
        #send-btn {
            padding: 12px 25px;
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-size: 16px;
            font-weight: bold;
        }
        #send-btn:hover {
            opacity: 0.9;
        }
        .emotion-tag {
            font-size: 0.75em;
            padding: 3px 10px;
            border-radius: 12px;
            background: #f1f3f4;
            color: #5f6368;
            margin-top: 8px;
            display: inline-block;
        }
        .timestamp {
            font-size: 0.7em;
            color: #999;
            margin-top: 5px;
            text-align: right;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 AI Empathy Bot</h1>
            <p>Your compassionate AI friend - I'm here to listen and understand</p>
        </div>
        
        <div class="chat-container" id="chatbox">
            <div class="message">
                <div class="message-bubble bot-bubble">
                    Hello there! 👋 I'm your AI Empathy Bot. I'm here to listen and understand how you're feeling. You can share anything that's on your mind - I'm here for you. 💙
                </div>
            </div>
        </div>
        
        <div class="input-container">
            <input type="text" id="user-input" placeholder="How are you feeling today?" autocomplete="off">
            <button id="send-btn">Send</button>
        </div>
    </div>

    <script>
        function getCurrentTime() {
            return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        }

        function addMessage(text, sender, emotions = []) {
            const chatbox = document.getElementById('chatbox');
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${sender}-message`;
            
            const bubbleDiv = document.createElement('div');
            bubbleDiv.className = `message-bubble ${sender}-bubble`;
            bubbleDiv.innerHTML = text;

            if (sender === 'bot' && emotions.length > 0) {
                const emotionTag = document.createElement('div');
                emotionTag.className = 'emotion-tag';
                emotionTag.textContent = `Detected: ${emotions.join(', ')}`;
                bubbleDiv.appendChild(emotionTag);
            }

            const timestamp = document.createElement('div');
            timestamp.className = 'timestamp';
            timestamp.textContent = getCurrentTime();
            bubbleDiv.appendChild(timestamp);

            messageDiv.appendChild(bubbleDiv);
            chatbox.appendChild(messageDiv);
            
            chatbox.scrollTop = chatbox.scrollHeight;
        }

        function sendMessage() {
            const input = document.getElementById('user-input');
            const message = input.value.trim();
            
            if (!message) return;

            addMessage(message, 'user');
            input.value = '';

            fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message })
            })
            .then(response => response.json())
            .then(data => {
                addMessage(data.response, 'bot', data.emotions || []);
            })
            .catch(error => {
                addMessage("Sorry, I'm having trouble connecting right now. Please try again.", 'bot');
            });
        }

        document.getElementById('send-btn').addEventListener('click', sendMessage);
        
        document.getElementById('user-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });

        // Focus the input field when page loads
        document.getElementById('user-input').focus();
    </script>
</body>
</html>
'''

# Emotion detection function
def detect_emotion(text):
    text_lower = text.lower()
    
    emotion_keywords = {
        'happy': ['happy', 'joy', 'excited', 'great', 'good', 'wonderful', 'amazing', 'fantastic', 'yay', 'awesome'],
        'sad': ['sad', 'depressed', 'unhappy', 'miserable', 'crying', 'hopeless', 'alone', 'lonely', 'heartbroken'],
        'angry': ['angry', 'mad', 'furious', 'annoyed', 'pissed', 'hate', 'rage', 'upset', 'frustrated'],
        'anxious': ['anxious', 'worried', 'nervous', 'stressed', 'overwhelmed', 'panic', 'scared', 'afraid'],
        'tired': ['tired', 'exhausted', 'burned out', 'fatigued', 'drained', 'sleepy', 'worn out']
    }
    
    detected_emotions = []
    for emotion, keywords in emotion_keywords.items():
        if any(keyword in text_lower for keyword in keywords):
            detected_emotions.append(emotion)
    
    return detected_emotions if detected_emotions else ['neutral']

# Response generator function
def generate_empathetic_response(detected_emotions):
    empathy_phrases = {
        'happy': [
            "That's wonderful to hear! I'm so glad you're feeling this way. 😊",
            "It's great that you're experiencing happiness! Tell me more about what's bringing you joy.",
            "Your happiness is contagious! I'd love to hear what's making you feel so good.",
            "This is beautiful to hear! Happiness looks good on you. 🌟"
        ],
        'sad': [
            "I'm really sorry you're feeling this way. That sounds difficult. 💙",
            "It's completely understandable to feel sad sometimes. I'm here to listen.",
            "Your feelings are valid. It's okay to not be okay. I'm with you.",
            "I can feel the weight in your words. Thank you for trusting me with this. 🫂"
        ],
        'angry': [
            "That sounds incredibly frustrating. Your feelings are valid. 🔥",
            "I can hear the anger in your words. That must be really tough to deal with.",
            "It's completely reasonable to feel angry in that situation. Would you like to talk more about it?",
            "That sounds really unfair. Anger is a natural response to what you're describing. ⚡"
        ],
        'anxious': [
            "I can sense the worry in your message. That sounds overwhelming. 🫂",
            "It's okay to feel anxious. Would you like to talk about what's on your mind?",
            "That sounds really stressful. Remember to breathe - I'm here with you.",
            "I hear the anxiety in your words. Let's take this one step at a time together. 🌊"
        ],
        'tired': [
            "It sounds like you're carrying a heavy load. Burnout is real. 💤",
            "I hear how exhausted you are. It's important to rest when you need to.",
            "Being tired can make everything feel harder. Be gentle with yourself.",
            "It sounds like you've been through a lot. Your body and mind need care right now. 🌙"
        ],
        'neutral': [
            "Thank you for sharing that with me. How are you really feeling?",
            "I hear you. Would you like to elaborate on how you're feeling?",
            "Thanks for reaching out. What's on your mind today?",
            "I'm listening. Feel free to share whatever's in your heart. 💫"
        ]
    }
    
    primary_emotion = detected_emotions[0]
    return random.choice(empathy_phrases[primary_emotion])

@app.route('/')
def home():
    return HTML

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json['message']
        
        if not user_message.strip():
            return jsonify({'response': "I'm here when you're ready to talk. 💭"})
        
        # Detect emotion and generate response
        emotions = detect_emotion(user_message)
        bot_response = generate_empathetic_response(emotions)
        
        response_data = {
            'response': bot_response,
            'emotions': emotions,
            'timestamp': datetime.datetime.now().strftime("%H:%M")
        }
        
        return jsonify(response_data)
        
    except Exception as e:
        return jsonify({'response': "I'm having trouble understanding right now. Could you try again? 🛠️"})

if __name__ == '__main__':
    print("🤖 Starting AI Empathy Bot Web Server...")
    print("📍 Open your browser and go to: http://127.0.0.1:5000")
    print("🛑 Press Ctrl+C to stop the server")
    app.run(debug=True)