import speech_recognition as sr
# pyright: ignore[reportMissingImports]
r = sr.Recognizer()
with sr.Microphone() as source:
    print("Say something...")
    audio = r.listen(source)

print("Got it.")