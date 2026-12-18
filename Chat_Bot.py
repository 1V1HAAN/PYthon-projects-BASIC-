#This is a chatbot in python that can answer basic questions 
import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Set voice and speaking speed
engine.setProperty('rate', 160)
engine.setProperty('volume', 1.0)

# Function for both text and voice responses
def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()


def chatbot():

    speak("Hello! I am a chatbot. My name is JARVIS and I can answer basic questions.")



    print("\n=== CHATBOT COMMANDS ===")
    print("1. What is your name?")
    print("2. What can you do?")
    print("3. Greet Me")
    print("4. Exit")

    command = input("\nEnter a command (1-4): ")

    if command == "1":
        engine.say("My name is JARVIS.")
        speak("My name is JARVIS.")

    elif command == "2":
        engine.say("I can answer basic questions and have a conversation with you.")
        speak("I can answer basic questions and have a conversation with you.")

    elif command == "3":
        name = input("Enter your name here: ")
        engine.say(f"Hello {name}! How are you?")
        speak(f"Hello {name}! How are you?")

    elif command == "4":
        engine.say("Goodbye! Have a nice day.")
        speak("Goodbye! Have a nice day.")
    

    else:
        engine.say("Invalid command. Please enter a number between 1 and 4.")
        speak("Invalid command. Please enter a number between 1 and 4.")


# Start chatbot
chatbot()
