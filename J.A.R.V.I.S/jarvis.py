import speech_recognition as sr
import os
import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def open_app(app_name):
    apps = {
        "chrome": "Google Chrome",
        "vscode": "Visual Studio Code",
        "spotify": "Spotify",
        "terminal": "Terminal",
        "safari": "Safari"
    }

    if app_name in apps:
        os.system(f"open -a '{apps[app_name]}'")
        speak(f"Opening {app_name}")
    else:
        speak("Application not found")

recognizer = sr.Recognizer()

with sr.Microphone() as source:
    speak("Jarvis activated. How can I help you sir?")
    print("Listening...")
    audio = recognizer.listen(source)

try:
    command = recognizer.recognize_google(audio).lower()
    print("You said:", command)

    if "open" in command:
        app = command.replace("open", "").strip()
        open_app(app)

except Exception as e:
    speak("Sorry sir, I did not understand.")