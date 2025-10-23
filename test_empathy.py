# test_empathy.py
from empathy_detector import EmpathyDetector
from response_generator import ResponseGenerator
from interactive_bot import InteractiveEmpathyBot

def test_empathy_detector():
    print("Testing Empathy Detector...")
    detector = EmpathyDetector()
    
    test_messages = [
        "I feel so sad and lonely today",
        "I'm really anxious about my upcoming presentation",
        "I'm so angry at what happened!",
        "I'm feeling stressed and overwhelmed with work",
        "I want to end it all"
    ]
    
    for message in test_messages:
        emotions = detector.detect_emotions(message)
        is_crisis = detector.is_crisis_situation(message)
        print(f"Message: {message}")
        print(f"Emotions: {emotions}")
        print(f"Crisis: {is_crisis}")
        print("-" * 50)

def test_response_generator():
    print("\nTesting Response Generator...")
    generator = ResponseGenerator()
    
    test_messages = [
        "I'm feeling really down today",
        "I'm so anxious I can't sleep",
        "Everything is making me angry lately",
        "I have so much work I'm completely stressed"
    ]
    
    for message in test_messages:
        response = generator.generate_response(message)
        print(f"User: {message}")
        print(f"Bot: {response['response']}")
        print(f"Emotions: {response['detected_emotions']}")
        print("-" * 50)

def test_interactive_bot():
    print("\nTesting Interactive Bot...")
    bot = InteractiveEmpathyBot()
    
    # Start conversation
    print(bot.start_conversation())
    
    # Test conversation
    test_convo = [
        "I've been feeling really sad lately",
        "I don't know, everything just feels hopeless",
        "I just feel like no one understands"
    ]
    
    for message in test_convo:
        print(f"User: {message}")
        response = bot.process_message(message)
        print(f"Bot: {response['response']}")
        print("-" * 50)
    
    # Get summary
    summary = bot.get_conversation_summary()
    print("Conversation Summary:", summary)

if __name__ == "__main__":
    test_empathy_detector()
    test_response_generator()
    test_interactive_bot()