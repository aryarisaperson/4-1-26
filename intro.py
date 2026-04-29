import pyttsx3, speech_recognition
engine=pyttsx3.init()
text=input("say something\n-")
engine.say(text)
engine.runAndWait()
