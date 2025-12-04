import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')

for i, voice in enumerate(voices):
    print(f"{i}: {voice.name} ({voice.id})")
0: Alex (com.apple.speech.synthesis.voice.Alex)
1: Victoria (com.apple.speech.synthesis.voice.Victoria)
2: Samantha (com.apple.speech.synthesis.voice.Samantha)
...
