import pyttsx3
engine = pyttsx3.init()
text="hello my class, welcome"
engine.setProperty('rate',150)
engine.setProperty('volume',1.0)
engine.say(text)
engine.runAndWait()