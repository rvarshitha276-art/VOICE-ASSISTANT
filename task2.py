import speech_recognition as sr   # For speech-to-text
import pyttsx3                    # For text-to-speech
import datetime                   # For time/date
import webbrowser                 # To open websites
import pyjokes                    # To tell jokes

# Initialize the recognizer and speaker
listener = sr.Recognizer()
speaker = pyttsx3.init()

def talk(text):
    """Speaks the given text."""
    print("Assistant:", text)
    speaker.say(text)
    speaker.runAndWait()

def listen():
    """Listens to the microphone and converts speech to text."""
    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            return command
    except:
        return ""

def run_assistant():
    """Checks the command and performs an action."""
    command = listen()

    if "time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        talk(f"The time is {time_now}")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        talk(f"Today's date is {today}")

    elif "joke" in command:
        joke = pyjokes.get_joke()
        talk(joke)

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        talk("Opening YouTube")

    elif "stop" in command or "exit" in command:
        talk("Goodbye!")
        exit()

    else:
        talk("I didn't understand. Please try again.")

# Start the assistant
talk("Hello! I am your assistant. How can I help you?")
while True:
    run_assistant()
