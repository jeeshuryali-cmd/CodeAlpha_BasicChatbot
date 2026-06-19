# Basic Chatbot Project
# CodeAlpha Internship

print("🤖 ChatBot: Hello! I am your chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("ChatBot: Hi! How are you?")

    elif user == "hi":
        print("ChatBot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("ChatBot: I am fine, thank you!")

    elif user == "what is your name":
        print("ChatBot: My name is CodeAlpha Bot.")

    elif user == "who created you":
        print("ChatBot: I was created using Python.")

    elif user == "good morning":
        print("ChatBot: Good Morning! Have a great day.")

    elif user == "good evening":
        print("ChatBot: Good Evening!")

    elif user == "thank you":
        print("ChatBot: You're welcome!")

    elif user == "bye":
        print("ChatBot: Goodbye! Have a nice day.")
        break

    else:
        print("ChatBot: Sorry, I don't understand that.")
