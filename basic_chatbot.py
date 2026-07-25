def chatbot():
    print("=" * 40)
    print("      WELCOME TO BASIC CHATBOT")
    print("=" * 40)
    print("Type 'bye' to exit the chatbot.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thank you! How about you?")

        elif user == "what is your name":
            print("Bot: My name is CodeBot.")

        elif user == "who created you":
            print("Bot: I was created using Python as a beginner chatbot project.")

        elif user == "what can you do":
            print("Bot: I can answer simple predefined questions.")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run the chatbot
chatbot()