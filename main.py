# main.py
from interactive_bot import InteractiveEmpathyBot
import json
from datetime import datetime

def main():
    bot = InteractiveEmpathyBot()
    
    print("=" * 60)
    print("🤗 AI EMPATHY BOT - Emotional Support Companion")
    print("=" * 60)
    print("\nType 'quit' to exit, 'reset' to start new conversation")
    print("Type 'help' for crisis resources\n")
    
    # Start conversation
    print(bot.start_conversation())
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\nThank you for chatting. Remember, you're not alone. Take care. 💙")
                break
                
            elif user_input.lower() == 'reset':
                print("\n" + "=" * 40)
                print("Starting new conversation...")
                print("=" * 40)
                print(bot.reset_conversation())
                continue
                
            elif user_input.lower() == 'help':
                print("\n🚨 CRISIS RESOURCES:")
                print("• National Suicide Prevention Lifeline: 1-800-273-8255")
                print("• Crisis Text Line: Text HOME to 741741")
                print("• Emergency Services: 911")
                print("• International Association for Suicide Prevention: https://www.iasp.info/")
                continue
                
            elif user_input.lower() == 'summary':
                summary = bot.get_conversation_summary()
                print(f"\n📊 Conversation Summary:")
                print(f"Total messages: {summary['total_messages']}")
                print(f"Emotions detected: {', '.join(summary['emotions_detected']) if summary['emotions_detected'] else 'None'}")
                continue
                
            # Process user message
            response_data = bot.process_message(user_input)
            print(f"\nEmpathy Bot: {response_data['response']}")
            
        except KeyboardInterrupt:
            print("\n\nThank you for chatting. Take care of yourself. 💙")
            break
        except Exception as e:
            print(f"\nI encountered an error. Let's continue our conversation.")
            print(f"Bot: I'm here for you. Could you please repeat that?")

if __name__ == "__main__":
    main()