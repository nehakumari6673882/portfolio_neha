import speech_recognition as sr
import pyttsx3
import pyautogui
import webbrowser
import os
import openai

#  OpenAI API Key
openai.api_key = "YOUR_API_KEY_HERE"

engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

        try:
            command = r.recognize_google(audio, language="en-in")
            print("You:", command)
            return command.lower()

        except:
            return ""

# AI ka brain he 
def ask_ai(question):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": question}]
        )
        return response['choices'][0]['message']['content']
    except:
        return "Mujhe samajh nahi aaya"

# Command Handler
def handle_command(command):

    if "chrome" in command:
        speak("Chrome open kar raha hu")
        os.system("start chrome")

    elif "youtube" in command:
        speak("YouTube open kar raha hu")
        webbrowser.open("https://youtube.com")

    elif "google" in command:
        speak("Google open kar raha hu")
        webbrowser.open("https://google.com")

    # Search
    elif "search" in command or "khojo" in command:
        query = command.replace("search", "").replace("khojo", "")
        speak(f"{query} search kar raha hu")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    # Mouse Control
    elif "mouse left" in command:
        pyautogui.moveRel(-100, 0)

    elif "mouse right" in command:
        pyautogui.moveRel(100, 0)

    elif "mouse up" in command:
        pyautogui.moveRel(0, -100)

    elif "mouse down" in command:
        pyautogui.moveRel(0, 100)

    elif "click" in command:
        pyautogui.click()

    elif "double click" in command:
        pyautogui.doubleClick()

    elif "scroll down" in command:
        pyautogui.scroll(-500)

    elif "scroll up" in command:
        pyautogui.scroll(500)

    # Typing
    elif "type" in command:
        text = command.replace("type", "")
        pyautogui.write(text)

    #  Volume
    elif "volume up" in command:
        pyautogui.press("volumeup")

    elif "volume down" in command:
        pyautogui.press("volumedown")

    #  System
    elif "shutdown" in command:
        speak("System shutdown ho raha hai")
        os.system("shutdown /s /t 1")

    elif "restart" in command:
        speak("System restart ho raha hai")
        os.system("shutdown /r /t 1")

    #  AI Conversation
    else:
        answer = ask_ai(command)
        speak(answer)

# Start Jarvis
speak("kartik  ready hai, aap bol sakte hain")

while True:
    command = listen()

    if command:
        handle_command(command)