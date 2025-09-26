# chatbot.py
def chatbot():
    print("Hello! I’m your simple chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("You: ").lower()
        if "hello" in user_input:
            print("Bot: Hi there! How can I help you?")
        elif "help" in user_input:
            print("Bot: Sure! I can answer simple questions about our service.")
        elif "bye" in user_input:
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: I’m not sure I understand. Try 'help'.")
            
if __name__ == "__main__":
    chatbot()
