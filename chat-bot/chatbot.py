print("🤖 ChatBot: Hello! I am your Python chatbot.")
print("Type 'bye' anytime to exit.\n")

def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"

    elif "your name" in user_input:
        return "I am a Python ChatBot created by you!"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking 😊"

    elif "help" in user_input:
        return "You can ask me general questions like my name, your age, greetings, etc."

    elif "age" in user_input:
        return "I do not have an age. I live in your computer!"

    elif "bye" in user_input:
        return "Goodbye! Have a wonderful day 😊"

    else:
        return "Sorry, I didn't understand that. Try asking something else."

# Main chat loop
while True:
    user = input("You: ")

    if user.lower() == "bye":
        print("ChatBot:", get_response(user))
        break

    print("ChatBot:", get_response(user))
