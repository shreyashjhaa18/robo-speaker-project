import pyttsx3

engine = pyttsx3.init()

print("Welcome To Robo Speaker 1.1 Created By Shreyash.")

while True:
    text = input("Enter What You Want Me To Speak (q to quit): ")

    if text.lower() == "q":
        engine.say("Bye Bye Friend!")
        engine.runAndWait()
        break

    engine.say(text)
    engine.runAndWait()
            