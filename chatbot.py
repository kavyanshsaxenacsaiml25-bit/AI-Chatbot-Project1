# Project 1: Rule-Based AI Chatbot
# Name: Kavyansh Saxena
# Internship: DecodeLabs AI Internship
# Batch: 2026

print("🤖 AI Chatbot Started!")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()

    if user == "hello":
        print("Bot: Hi there!")

    elif user == "hi":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. Thanks for asking!")

    elif user == "your name":
        print("Bot: My name is DecodeBot.")

    elif user == "time":
        print("Bot:", datetime.now().strftime("%H:%M:%S"))

    elif user == "date":
        print("Bot:", datetime.now().strftime("%d-%m-%Y"))

    elif user == "good morning":
        print("Bot: Good Morning! Have a great day.")

    elif user == "good night":
        print("Bot: Good Night! Sweet dreams.")

    elif user == "thanks":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! 👋")
        break

    else:
        print("Bot: Sorry, I don't understand.")