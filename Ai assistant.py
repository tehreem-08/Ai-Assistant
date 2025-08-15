import pyttsx3
import datetime
import webbrowser
import wikipedia

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def greet_user():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        greet = "Good morning!"
    elif 12 <= hour < 18:
        greet = "Good afternoon!"
    else:
        greet = "Good evening!"
    speak(f"{greet} I am your assistant. How can I help you today?")

def process_command(command):
    if "wikipedia" in command:
        topic = command.replace("wikipedia", "").strip() 
        speak(f"Searching Wikipedia for {topic}")
        try:
            summary = wikipedia.summary(topic, sentences=2)
            speak(summary)
        except Exception as e:
            speak("Sorry, I couldn't find anything for that.")
    elif "open google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")
    elif "open youtube" in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
    elif "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")
    elif "your name" in command:
        speak("I am your Python assistant.")
    elif "my college" in command:
        speak("Sage University")
    elif"i love you" in command:
        speak("i love you too,")
    
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return False
    
    else:
        speak("I'm not sure how to help with that.")
    return True

def main():
    greet_user()
    while True:
        command = input("\nYou: ").lower()
        if not process_command(command):
            break

if __name__ == "__main__":
    main()
