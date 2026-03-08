# chat_terminal.py
from bot import get_response

print("Welcome to SimpleBot! Type 'exit' to quit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Bot: Goodbye!")
        break
    response = get_response(user_input)
    print(f"Bot: {response}")