# Rule-Based AI Chatbot

print("=" * 45)
print("      Welcome to Rule-Based AI Chatbot")
print("=" * 45)

while True:
    user_input = input("\nYou: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user_input == "how are you":
        print("Bot: I am doing great. Thanks for asking!")

    elif user_input in ["your name", "what is your name"]:
        print("Bot: My name is RuleBot.")

    elif user_input == "help":
        print("Bot: Available commands:")
        print("- hi")
        print("- hello")
        print("- how are you")
        print("- your name")
        print("- time")
        print("- date")
        print("- help")
        print("- bye")

    elif user_input == "time":
        from datetime import datetime
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current Time =", current_time)

    elif user_input == "date":
        from datetime import datetime
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date =", current_date)

    elif user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a wonderful day.")
        break

    else:
        print("Bot: Sorry, I don't understand that command.")