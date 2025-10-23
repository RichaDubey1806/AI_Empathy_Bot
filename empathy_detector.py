# empathy_detector.py
import re
from typing import List, Dict
import json

class EmpathyDetector:
    def __init__(self):
        self.emotion_patterns = {
            'sadness': {
                'keywords': ['sad', 'depressed', 'hopeless', 'empty', 'crying', 'tears', 'miserable', 'unhappy', 'down'],
                'intensity_indicators': ['so sad', 'very depressed', 'extremely unhappy']
            },
            'anxiety': {
                'keywords': ['anxious', 'worried', 'nervous', 'panic', 'overwhelmed', 'scared', 'afraid', 'stressed'],
                'intensity_indicators': ['panic attack', 'so anxious', 'very worried', 'can\'t breathe']
            },
            'anger': {
                'keywords': ['angry', 'mad', 'furious', 'frustrated', 'annoyed', 'irritated', 'hate', 'rage'],
                'intensity_indicators': ['so angry', 'very frustrated', 'extremely mad']
            },
            'loneliness': {
                'keywords': ['lonely', 'alone', 'isolated', 'abandoned', 'no one cares', 'no friends'],
                'intensity_indicators': ['so lonely', 'completely alone', 'no one understands']
            },
            'stress': {
                'keywords': ['stressed', 'overwhelmed', 'pressure', 'burnt out', 'exhausted', 'tired', 'pressure'],
                'intensity_indicators': ['so stressed', 'completely overwhelmed', 'can\'t handle it']
            }
        }
    
    def detect_emotions(self, text: str) -> Dict:
        """Detect emotions and their intensity from text"""
        text_lower = text.lower()
        detected_emotions = {}
        
        for emotion, patterns in self.emotion_patterns.items():
            keyword_count = sum(1 for keyword in patterns['keywords'] if keyword in text_lower)
            intensity_count = sum(1 for indicator in patterns['intensity_indicators'] if indicator in text_lower)
            
            if keyword_count > 0:
                intensity = 'high' if intensity_count > 0 else 'medium' if keyword_count > 2 else 'low'
                detected_emotions[emotion] = {
                    'intensity': intensity,
                    'confidence': min(keyword_count * 0.2 + intensity_count * 0.3, 1.0)
                }
        
        return detected_emotions
    
    def is_crisis_situation(self, text: str) -> bool:
        """Detect if the user is in immediate crisis"""
        crisis_phrases = [
            r'i want to die', r'kill myself', r'end it all', r'no reason to live',
            r'better off without me', r'can\'t go on', r'suicide'
        ]
        
        text_lower = text.lower()
        return any(re.search(phrase, text_lower) for phrase in crisis_phrases)