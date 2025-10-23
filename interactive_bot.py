# interactive_bot.py
from response_generator import ResponseGenerator
from typing import List, Dict
import json
from datetime import datetime

class InteractiveEmpathyBot:
    def __init__(self):
        self.response_generator = ResponseGenerator()
        self.conversation_history = []
        self.user_name = None
        
    def start_conversation(self) -> str:
        """Start a new conversation"""
        welcome_messages = [
            "Hello there. I'm here to listen and support you. How are you feeling today?",
            "Welcome. This is a safe space to share what's on your mind. How can I support you today?",
            "Hi, I'm your emotional support companion. What would you like to talk about?",
            "Hello. I'm here to listen without judgment. What's been on your mind lately?"
        ]
        
        import random
        welcome_message = random.choice(welcome_messages)
        
        self.conversation_history.append({
            'role': 'bot',
            'message': welcome_message,
            'timestamp': datetime.now().isoformat()
        })
        
        return welcome_message
    
    def process_message(self, user_message: str) -> Dict:
        """Process user message and return response"""
        # Add user message to history
        self.conversation_history.append({
            'role': 'user',
            'message': user_message,
            'timestamp': datetime.now().isoformat()
        })
        
        # Generate response
        response_data = self.response_generator.generate_response(
            user_message, 
            self.conversation_history
        )
        
        # Add bot response to history
        self.conversation_history.append({
            'role': 'bot',
            'message': response_data['response'],
            'timestamp': datetime.now().isoformat(),
            'emotions': response_data['detected_emotions'],
            'is_crisis': response_data['is_crisis']
        })
        
        return response_data
    
    def get_conversation_summary(self) -> Dict:
        """Get summary of the conversation"""
        if not self.conversation_history:
            return {}
        
        emotions_detected = []
        for entry in self.conversation_history:
            if 'emotions' in entry and entry['emotions']:
                emotions_detected.extend(entry['emotions'].keys())
        
        return {
            'total_messages': len(self.conversation_history),
            'user_messages': len([m for m in self.conversation_history if m['role'] == 'user']),
            'bot_messages': len([m for m in self.conversation_history if m['role'] == 'bot']),
            'emotions_detected': list(set(emotions_detected)),
            'has_crisis': any(m.get('is_crisis', False) for m in self.conversation_history)
        }
    
    def reset_conversation(self):
        """Reset the conversation history"""
        self.conversation_history = []
        return self.start_conversation()