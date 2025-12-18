def speak(audio):
       pass      #For now, we will write the conditions later.

import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os



 

engine = pyttsx3.init('sapi5')

voices= engine.getProperty('voices') #getting details of current voice

engine.setProperty('voice', voices[0].id)

def speak(audio):
 engine.say(audio) 
 engine.runAndWait() #Without this command, speech will not be audible to us.

def wishme():

    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")
    elif hour>=12 and hour<18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

speak("I am Jarvis Maim Please tell me how may i help you?")

def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in') #Using google for voice recognition.
        print(f"User said: {query}\n")  #User query will be printed.

    except Exception as e:
        # print(e)    
        print("Say that again please...")   #Say that again will be printed in case of improper voice 
        return "None" #None string will be returned
    return query
 

if __name__=="__main__":
    speak("Code With Ishika")

    wishme() 
    while True:
        query=takeCommand().lower()
        if 'wikipedia' in query:
            speak('Searching Wikipedia....')
            query=query.replace('wikipedia','').replace('according to','')
            results=wikipedia.summary(query,sentences=2)
            speak('According to wikipedia')
            speak(results)  
            print(results)  

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'open facebook' in query:
            webbrowser.open("facebook.com")

        elif 'play music' in query:
            music_dir="C:\\Users\\ishik\\OneDrive\\Desktop\\Flappy\\gallery\\audio"
            songs=os.listdir(music_dir)
            print(songs)
            os.startfile(os.path.join(music_dir,songs[0]))

        elif 'the time' in query:
             strTime = datetime.datetime.now().strftime("%H:%M:%S")    
             print(f"Maim, the time is {strTime}")

        elif 'open code' in query:
            codePath = "C:\\Users\\ishik\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'stop' in query:
            speak("Good bye! Maim, Have a nice day")
            exit()
           




 