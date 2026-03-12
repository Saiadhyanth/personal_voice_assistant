import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pywhatkit
import os
import time
import urllib.parse

engine = pyttsx3.init()
voices = engine.getProperty('voices')

female_voices = [v for v in voices if "female" in v.name.lower() or "zira" in v.name.lower()]
if len(female_voices) > 1:
    engine.setProperty('voice', female_voices[1].id)
elif female_voices:
    engine.setProperty('voice', female_voices[0].id)
else:
    engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 200)
engine.setProperty('volume', 1.0)

COMET_PATH = r"C:\Users\m.sai adhyanth\AppData\Local\Perplexity\Comet\Application\comet.exe"

def speak(text):
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

def wish_user():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        greet = "Good Morning"
    elif 12 <= hour < 18:
        greet = "Good Afternoon"
    else:
        greet = "Good Evening"
    speak(f"{greet}, Sir. I am Jarvis, ready for your command.")

def take_command():
    r = sr.Recognizer()
    r.dynamic_energy_threshold = False
    r.energy_threshold = 300
    r.pause_threshold = 0.5
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source, timeout=4, phrase_time_limit=4)
    try:
        query = r.recognize_google(audio, language='en-in')
        print(f"You said: {query}")
        return query.lower().strip()
    except:
        return ""

def tell_day_time():
    now = datetime.datetime.now()
    speak(f"Sir, it is {now.strftime('%I:%M %p')} on {now.strftime('%B %d, %Y')}.")

def open_app(query):
    try:
        if 'chrome' in query:
            speak("Opening Chrome.")
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
        elif 'youtube music' in query:
            speak("Opening YouTube Music.")
            webbrowser.open("https://music.youtube.com")
        elif 'youtube' in query:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")
        elif 'whatsapp' in query:
            speak("Opening WhatsApp Web.")
            webbrowser.open("https://web.whatsapp.com")
        elif 'comet' in query:
            speak("Opening Comet.")
            os.startfile(COMET_PATH)
        else:
            speak("Application not found.")
    except:
        speak("Command failed, Sir.")

def search_music(query):
    try:
        song = query.replace('play', '').strip()
        speak(f"Playing {song}.")
        pywhatkit.playonyt(song)
    except:
        speak("Failed to play song.")

def search_music_flow():
    speak("Please say the song name.")
    title = take_command()
    if not title:
        speak("No song name detected, Sir.")
        return
    url = "https://music.youtube.com/search?q=" + urllib.parse.quote_plus(title)
    speak(f"Searching {title} on YouTube Music.")
    webbrowser.open(url)

def main():
    wish_user()
    while True:
        query = take_command()
        if not query:
            continue
        if 'time' in query or 'date' in query:
            tell_day_time()
        elif 'open' in query:
            open_app(query)
        elif 'play' in query:
            search_music(query)
        elif 'search music' in query:
            search_music_flow()
        elif 'hello' in query or 'hi' in query:
            speak("Hello Sir, how are you?")
        elif 'how are you' in query:
            speak("I am running at full speed, Sir.")
        elif 'who are you' in query:
            speak("I am Jarvis, your AI assistant.")
        elif 'exit' in query or 'stop' in query or 'quit' in query:
            speak("Goodbye Sir, shutting down now.")
            break
        else:
            speak("Command not recognized, Sir.")

if __name__ == "__main__":
    main()
