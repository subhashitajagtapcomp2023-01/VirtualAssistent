from gtts import gTTS
import subprocess
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import smtplib
import tempfile

def speak(text):
    tts = gTTS(text=text, lang='en', tld='co.in')  # Indian accent
    with tempfile.NamedTemporaryFile(delete=True, suffix=".mp3") as fp:
        tts.save(fp.name)
        subprocess.call(['afplay', fp.name])  # macOS default audio player

def wishMe():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning!")
    elif hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am Subhashita's assistant radhya. How may I help you?")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("🔍 Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"🗣️ You said: {query}")
    except Exception:
        print("⚠️ Could not understand. Please repeat...")
        return "None"
    return query

def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login('youremail@gmail.com', 'your-app-password')  # Use App Password
    server.sendmail('youremail@gmail.com', to, content)
    server.close()

if __name__ == "__main__":
    speak("Hello Subhashita, I'm your assistant radhya.")
    wishMe()

    while True:
        query = takeCommand().lower()

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                speak(results)
            except:
                speak("Sorry, I couldn't find anything.")

        elif 'open youtube' in query:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")

        elif 'open google' in query:
            webbrowser.open("https://www.google.com")
            speak("Opening Google")

        elif 'open stackoverflow' in query:
            webbrowser.open("https://stackoverflow.com")
            speak("Opening Stack Overflow")

        elif 'play music' in query:
            music_dir = '/Users/subhashitajagtap/Music'
            try:
                songs = os.listdir(music_dir)
                if songs:
                    os.system(f"open '{os.path.join(music_dir, songs[0])}'")
                    speak("Playing music")
                else:
                    speak("No songs found in your Music folder.")
            except:
                speak("Couldn't play music.")

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'open code' in query:
            os.system("open -a 'Visual Studio Code'")
            speak("Opening Visual Studio Code")

        elif 'email to harry' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "harryyourEmail@gmail.com"
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry, I couldn’t send the email.")

        elif 'exit' in query or 'stop' in query:
            speak("Goodbye, Subhashita!")
            break

        else:
            speak("Sorry, I didn't understand that command.")
