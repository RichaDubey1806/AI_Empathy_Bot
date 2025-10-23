# response_generator.py
import random
from typing import Dict, List
from empathy_detector import EmpathyDetector

class ResponseGenerator:
    def __init__(self):
        self.detector = EmpathyDetector()
        
        self.empathy_responses = {
            'sadness': [
                "I hear the pain in your words, and I want you to know you're not alone in this.",
                "It sounds like you're carrying a heavy weight right now. Thank you for sharing that with me.",
                "Your feelings are completely valid. Would it help to talk more about what's troubling you?",
                "I can sense the sadness in your message. Remember, it's okay to not be okay sometimes."
            ],
            'anxiety': [
                "I understand how overwhelming anxiety can feel. Let's breathe through this together.",
                "That sounds really stressful. Would you like to try a quick grounding exercise?",
                "Anxiety can make everything feel so big. Remember to be gentle with yourself right now.",
                "I'm here with you in this anxious moment. You're safe to share whatever you're feeling."
            ],
            'anger': [
                "I can feel the frustration in your words. It's completely understandable to feel that way.",
                "That sounds incredibly frustrating. Your anger is valid given what you're experiencing.",
                "It's okay to feel angry. Would it help to explore what's beneath that anger?",
                "I hear the intensity in your message. Let's work through this together."
            ],
            'loneliness': [
                "Feeling lonely can be so painful. I'm here with you right now.",
                "You're reaching out, and that takes courage. I'm listening carefully.",
                "Loneliness can feel isolating, but you're not alone in this conversation.",
                "I understand how lonely it can feel sometimes. Thank you for trusting me with your feelings."
            ],
            'stress': [
                "That sounds incredibly stressful. Let's break this down together.",
                "Stress can feel overwhelming. Remember to be kind to yourself during this time.",
                "I hear how much pressure you're under. Would it help to prioritize what feels most urgent?",
                "You're dealing with a lot right now. Let's find some moments of calm together."
            ]
        }
        
        self.follow_up_questions = [
            "How has this been affecting your daily life?",
            "What would feel supportive to you right now?",
            "Would you like to explore this feeling more together?",
            "What do you need most in this moment?",
            "How long have you been feeling this way?",
            "Is there something specific that triggered these feelings?"
        ]
    
    def generate_response(self, user_message: str, conversation_history: List[Dict] = None) -> Dict:
        """Generate empathetic response based on user message"""
        
        # Detect crisis first
        if self.detector.is_crisis_situation(user_message):
            return self._generate_crisis_response()
        
        # Detect emotions
        emotions = self.detector.detect_emotions(user_message)
        
        # Generate appropriate response
        if emotions:
            primary_emotion = max(emotions.items(), key=lambda x: x[1]['confidence'])[0]
            empathy_response = random.choice(self.empathy_responses.get(primary_emotion, [self._get_neutral_response()]))
        else:
            empathy_response = self._get_neutral_response()
        
        # Add follow-up question
        follow_up = random.choice(self.follow_up_questions)
        
        response = f"{empathy_response} {follow_up}"
        
        return {
            'response': response,
            'detected_emotions': emotions,
            'is_crisis': False
        }
    
    def _generate_crisis_response(self) -> Dict:
        """Generate response for crisis situations"""
        crisis_response = """I'm really concerned about what you're sharing with me. 

Your life is precious and there are people who want to help you right now:

🔴 IMMEDIATE HELP:
• National Suicide Prevention Lifeline: 1-800-273-8255
• Crisis Text Line: Text HOME to 741741
• Emergency Services: 911 or your local emergency number

You don't have to go through this alone. Please reach out to one of these resources right now.

I'm here with you while you take this important step."""
        
        return {
            'response': crisis_response,
            'detected_emotions': {'crisis': {'intensity': 'high', 'confidence': 1.0}},
            'is_crisis': True
        }
    
    def _get_neutral_response(self) -> str:
        """Get neutral response when no specific emotion is detected"""
        neutral_responses = [
            "Thank you for sharing that with me. I'm here to listen.",
            "I appreciate you opening up about this. Tell me more.",
            "I'm listening carefully to what you're saying.",
            "Thank you for trusting me with this. How can I support you?"
        ]
        return random.choice(neutral_responses)