import speech_recognition as sr
import webbrowser
import requests
from openai import OpenAI
from gtts import gTTS
import os
import time
 
import os
import pygame

news_api = "0a8a621b089e4a75924f8b74657ab6d0"

def speak(text):
    print(f"Assistant: {text}")
    filename = os.path.join(os.getcwd(), "temp.mp3")
    
    # Generate TTS file
    tts = gTTS(text=text, lang='en')
    tts.save(filename)
    
    # Play using pygame
    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    
    # Wait until audio finishes
    while pygame.mixer.music.get_busy():


        
        pygame.time.Clock().tick(10)
    
    # Close mixer before removing file
    pygame.mixer.quit()
    os.remove(filename)

recognizer = sr.Recognizer()

def aiProcess(command):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key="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",
    )

    completion = client.chat.completions.create(
        model="deepseek/deepseek-r1:free",
        messages=[
            {"role": "system", "content": "You are a virtual assistant named Hello skilled in general tasks like Alexa and Google Assistant."},
            {"role": "user", "content": command}
        ]
    )
    return completion.choices[0].message.content

def get_news(country="in"):
    url = f"https://newsapi.org/v2/top-headlines?country={country}&category=general&apiKey={news_api}"
    r = requests.get(url)
    print("Status Code:", r.status_code)
    if r.status_code != 200:
        return []
    data = r.json()
    articles = data.get('articles', [])
    if not articles and country=="in":
        return get_news("us")
    return articles

def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
        speak("Opening Google")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
        speak("Opening Facebook")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
        speak("Opening LinkedIn")
    elif "news" in c:
        try:
            articles = get_news()
            if not articles:
                speak("Sorry, no news available right now.")
            else:
                speak("Here are the top 5 news headlines.")
                for article in articles[:5]:
                    title = article.get('title', 'No title available')
                    print("Headline:", title)
                    speak(title)
        except Exception as e:
            speak(f"Error fetching news: {e}")
    else:
        try:
            output = aiProcess(c)
            speak(output)
        except Exception as e:
            speak(f"Error processing AI command: {e}")

if __name__ == "__main__":
    with sr.Microphone() as source:
        print("Calibrating microphone for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=2)

    speak("Say 'Hello' to activate me.")
    active = False

    while True:
        with sr.Microphone() as source:
            print("\nListening...")
            audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio).strip()
            print(f"You said: {command}")

            if "hello" in command.lower():
                active = True
                speak("How can i help you")
                continue

            if "exit" in command.lower() or "stop" in command.lower():
                speak("Goodbye Shubham!")
                break

            if active:
                processCommand(command)
            else:
                print("(Assistant sleeping, waiting for 'Hello')")

        except sr.UnknownValueError:
            print("Did not catch that properly!")
            continue
        except sr.RequestError as e:
            speak(f"Could not request results; {e}")
