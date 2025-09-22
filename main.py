import speech_recognition as sr
import webbrowser 
import pyttsx3

recognizer= sr.Recognizer()


def speak(text):
    ttsx= pyttsx3.init()
    ttsx.say(text)
    ttsx.runAndWait()

def process_command(command):
    command= command.lower()
    if "pankaj" in command:
        speak("Bolo Nittu kya huya")
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open stack overflow" in command:
        speak("Opening Stack Overflow")
        webbrowser.open("https://stackoverflow.com")
    elif "what is your name" in command:
        speak("I am your personal assistant.")  

    else:
        #speak("Sorry, I didn't understand that command.")
        pass

if __name__== "__main__":
    speak("Initialising.How can I help you?")
    while True:
        with sr.Microphone() as source: 
            print("Listening...")
            audio= recognizer.listen(source,timeout=5,phrase_time_limit=10) 
            try:
                text= recognizer.recognize_google(audio)
                if(text.lower() == "exit"):
                    speak("Goodbye! take care Pankaj")
                    break
                if "pankaj" in text.lower():
                    speak("Yes, I am listening.")   
                    with sr.Microphone() as source:
                        print("Pankaj Active")
                        audio= recognizer.listen(source,timeout=5,phrase_time_limit=10)
                        text= recognizer.recognize_google(audio)
                        print("You said: ", text)
                        process_command(text)
            except sr.UnknownValueError:
                print("Sorry, I did not understand that.")


