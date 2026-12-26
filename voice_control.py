import speech_recognition as sr
import webbrowser
import subprocess
import sys

def speak(text):
    print(f"[AI]: {text}")

def listen_and_act():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
    
    try:
        command = r.recognize_google(audio).lower()
        print(f"You said: {command}")
        
        if "open gmail" in command:
            webbrowser.open("https://mail.google.com")
            speak("Opening Gmail.")
        elif "open browser" in command:
            webbrowser.open("https://www.google.com")
            speak("Opening browser.")
        else:
            speak("Command not recognized.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    listen_and_act()
