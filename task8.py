# Simple Rule-Based Chatbot using if-else

print("....Hello! I am ChatBot.....\nType 'bye' any time to end the chat")

while True:
    user_input = input("You: ")

    if user_input in ["hello","hi","hey"]:
        print("Bot: Hi there! How can I help you?")
    elif "how are you" in user_input:
        print("Bot: I'm doing great! How about you?")
    elif "your name" in user_input:
        print("Bot: I am a simple chatbot built using python!.")
    elif "bye" in user_input:
        print("Bot: Goodbye! Have a great day.")
        break
    else:
        print("Bot: Sorry, I don't understand that.")