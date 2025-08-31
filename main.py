import eel
import pyttsx3
import speech_recognition as sr
import pywhatkit
import wikipedia
import pyjokes
import webbrowser
import re
import time
import pyautogui
import keyboard
import os
import datetime
import random
import google.generativeai as genai

eel.init("web")

engine = pyttsx3.init()
listener = sr.Recognizer()

GOOGLE_API_KEY = "AIzaSyDbLm5DoAT9olM0qtfPpp34oiVh5Y-FVuk" 
genai.configure(api_key=GOOGLE_API_KEY)

model = genai.GenerativeModel('gemini-1.5-pro')

def talk(text):

    engine.say(text)
    engine.runAndWait()

def take_command():

    try:

        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            
            command = listener.recognize_google(voice)
            command = command.lower()
            return command
    except:

        return ""

def ask_gemini(query):
    """Function to get answers from Gemini AI"""
    try:

        response = model.generate_content(query)
        return response.text
    
    except Exception as e:

        print(f"Error with Gemini API: {e}")
        return "Sorry, I encountered an issue with my AI system. Please try again."

def process_command(command):
    
    response = "Sorry, I couldn't understand that."

    
    if "hi" in command:

        response = "Hi sir, How can I assist you?"
        talk(response)
        return {"query": command, "answer": response}

    elif "welcome" in command:

        response = "welcome sir, how can i assist you?"
        talk(response)
        return {"query": command, "answer": response}

    elif "hello" in command:

        response = "Hello sir, How can I assist you?"
        talk(response)
        return {"query": command, "answer": response}
    
    elif "your name" in command:

        response = "My name is jarvis"
        talk(response)
        return {"query": command, "answer": response}
    
    elif "date" in command: 

        d = datetime.date.today().strftime('%B %d, %Y')
        response = "today's date is "+d
        talk(response)
        return {"query": command, "answer": response}

    elif "what's the time now" in command:

        t = datetime.datetime.now().strftime('%I:%M %p')
        response = "the current time is "+t
        talk(response)
        return {"query": command, "answer": response}
    
    elif "what is the time now" in command:

        t = datetime.datetime.now().strftime('%I:%M %p')
        response = "the current time is "+t
        talk(response)
        return {"query": command, "answer": response}

    elif "are you there" in command:

        response = "Yes sir, I am here to help you."
        print("Bot : "+response)
        talk(response)
        return {"query": command, "answer": response}

    elif "tell me about " in command:

        try:

            person = command.replace("tell me about", "").strip()
            response = wikipedia.summary(person, sentences=1)
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

        except:

            response = "I couldn't find information on that."
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

    elif "get information about" in command :

        try:

            person = command.replace("get information about", "").strip()
            response = wikipedia.summary(person, sentences=3)
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

        except:

            response = "I couldn't find information on that."
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

    elif "who is " in command:

        try:

            person = command.replace("who is", "").strip()
            response = wikipedia.summary(person, sentences=1)
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

        except:

            response = "I couldn't find information on that."
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

    elif "do you love me" in command :

        response = "Sorry, I do not have any feelings. I am a virtual voice."
        print("Bot: " + response)
        talk(response)
        return {"query": command, "answer": response}
    
    elif "are you single" in command : 

        response = "Sorry, I do not have any feelings. I am a virtual voice."
        print("Bot: " + response)
        talk(response)
        return {"query": command, "answer": response}
    
    elif "i love you" in command:

        response = "Sorry, I do not have any feelings. I am a virtual voice."
        print("Bot: " + response)
        talk(response)
        return {"query": command, "answer": response}

    elif "joke" in command:

        response = pyjokes.get_joke()
        print("Bot: " + response)
        talk(response)
        return {"query": command, "answer": response}

    elif "search" in command :
        
        search = command.replace("search", "")

        response = "Searching for" + search
        talk(response)
        time.sleep(1)    
        webbrowser.open('https://www.google.com')
        time.sleep(3)
        pyautogui.typewrite(search, interval=0.3)
        pyautogui.press('enter')
        return {"query": command, "answer": response}
    
    elif "what is" in command and any(op in command for op in ["plus", "minus", "times", "divided by", "over", "+", "-", "*", "/"]):

        try:

            command = command.replace("what is ", "")
            command = command.replace("plus", "+").replace("minus", "-")\
                        .replace("times", "*").replace("multiplied by", "*")\
                        .replace("divided by", "/").replace("over", "/")

            result = eval(command)
            response = f"{command} is: {result}"
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}
        
        except:

            response = "I couldn't understand the math command."
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

    elif "set a timer for" in command or "set me a timer for" in command:

        try:

            match = re.search(r"(\d+)\s*(second|seconds|minute|minutes|hour|hours)", command)
            talk(command.replace("set","setting"))

            if match:

                duration = int(match.group(1))
                unit = match.group(2)

                if "minute" in unit:

                    duration *= 60

                elif "hour" in unit:

                    duration *= 3600

                response = f"Setting a timer for {match.group(1)} {unit}."
                time.sleep(duration)
                response = "Time's up!"
                print("Bot: " + response)
                talk(response)
                return {"query": command, "answer": response}
            
            else:
                response = "Please specify the duration clearly."
                print("Bot: " + response)
                talk(response)
                return {"query": command, "answer": response}
            
        except:

            response = "Error setting the timer."
            print("Bot: " + response)
            talk(response)
            return {"query": command, "answer": response}

    elif "play from spotify" in command:

        song = command.replace("play from spotify", "").strip()
        talk(f"Alright,sir. Playing the song '{
             song}' as you asked for from Spotify.")
        
        pyautogui.press('win')
        time.sleep(1)

        pyautogui.write('Spotify')
        time.sleep(1)

        pyautogui.press('enter')
        time.sleep(4)

        pyautogui.hotkey('ctrl', 'k')
        time.sleep(1)

        pyautogui.write(song, interval=0.3)
        time.sleep(1)

        keyboard.send("enter")
        time.sleep(2)

        talk(f"The {song} is playing")
        time.sleep(1)

        pyautogui.press("space")
        response = (f"playing {song} from spotify")
        print("Bot: " + response)

        return {"query": command, "answer": response}
    
    elif "play from youtube" in command:

        song = command.replace("play from youtube", "")
        response = f"Playing {song} from YouTube."
        print("Bot: " + response)
        pywhatkit.playonyt(song)
        talk(response)
        return {"query": command, "answer": response}

    elif "open" in command:

        command = command.replace("open","")

        if "google" in command:

            response = "opening google"
            talk("opening google")
            webbrowser.open("https://www.google.com")
            return {"query": command, "answer": response}
        
        elif "youtube" in command:

            response = "opening youtube"
            talk("opening youtube")
            webbrowser.open("https://www.youtube.com")
            return {"query": command, "answer": response}

        elif "facebook" in command:

            response = "opening facebook"
            talk("opening facebook")
            webbrowser.open("https://www.facebook.com")
            return {"query": command, "answer": response}
        
        elif "twitter" in command:

            response = "opening twitter"
            talk("opening twitter")
            webbrowser.open("https://twitter.com")
            return {"query": command, "answer": response}

        elif "instagram" in command:

            response = "opening instagram"
            talk("opening instagram")
            webbrowser.open("https://www.instagram.com")
            return {"query": command, "answer": response}

        elif "github" in command:

            response = "opening github"
            talk("opening github")
            webbrowser.open("https://github.com")
            return {"query": command, "answer": response}

        elif "chatgpt" in command:

            response = "opening chatgpt"
            talk("opening chatgpt")
            webbrowser.open("https://chat.openai.com")
            return {"query": command, "answer": response}

        elif "notepad" in command:

            response = "opening notepad"
            talk("opening notepad")
            os.system("notepad.exe")
            return {"query": command, "answer": response}

        elif "calculator" in command:

            response = "opening calculator"
            talk("opening calculator")
            os.system("calc.exe")
            return {"query": command, "answer": response}

        elif "word" in command:

            response = "opening word"
            talk("opening word")
            os.system("start winword")
            return {"query": command, "answer": response}

        elif "excel" in command:

            response = "opening excel"
            talk("opening excel")
            os.system("start excel")
            return {"query": command, "answer": response}

    elif "shutdown" in command:

        response = "shutting down your computer"
        talk("Shutting down your computer")
        os.system("shutdown /s /t 5") 
        return {"query": command, "answer": response}
        
    elif "restart" in command:

        response = "restarting your computer"
        talk("restarting your computer")
        os.system("shutdown /r /t 5")
        return {"query": command, "answer": response}

    elif "lock my computer" in command or "lock my system" in command:

        response = "locking your computer"
        os.system("rundll32.exe user32.dll,LockWorkStation")
        talk(response)
        return {"query": command, "answer": response}
         
    elif "sleep mode" in command:
        
        response= "putting your system to sleep"
        talk(response)
        time.sleep(3)
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    elif "flip a coin" in command:

        result = random.choice(["Heads", "Tails"])
        response = "The coin landed on "+result
        print(response)
        talk(response)
        return {"query": command, "answer": response}
    
    elif "roll a dice" in command:

        response = random.randint(1, 6)
        print(response)
        talk(response)
        return {"query": command, "answer": response}
    
    elif "ask gemini" in command:

        question = command.replace("ask gemini", "").strip()
        response = ask_gemini(question)
        print("Bot: " + response)
        talk(response)
        return {"query": command, "answer": response}
    
    else:
        
        print("Bot: I don't have a direct answer for that. Let me check with Gemini.")
        talk("I don't have a direct answer for that. Let me check with Gemini.")
        gemini_response = ask_gemini(command)
        print("Bot (Gemini): " + gemini_response)
        talk(gemini_response)
        return {"query": command, "answer": gemini_response}


@eel.expose
def run_jarvis():
    command = take_command()
    return process_command(command)

@eel.expose
def process_text_input(text_input):
    
    if not text_input:

        return {"query": "", "answer": "I didn't receive any input. Please try again."}

    command = text_input.lower().strip()
    
    return process_command(command)

width, height = pyautogui.size()

eel.start("index.html", size=(width, height))