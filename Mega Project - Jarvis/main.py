import speech_recognition as sr
import webbrowser
import pyttsx3
import requests

import musicLibrary

recognizer = sr.Recognizer()

newsapi = "d53b932e22b1458b8bc457f1acf47db4"      #Replace with your actual NewsAPI key


def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def processCommand(c):
    lower_c = c.lower()

    if "open google" in lower_c:
        webbrowser.open("https://www.google.com")

    elif "open youtube" in lower_c:
        webbrowser.open("https://www.youtube.com")

    elif "open facebook" in lower_c:
        webbrowser.open("https://www.facebook.com")

    elif "open twitter" in lower_c:
        webbrowser.open("https://www.twitter.com")

    elif "open instagram" in lower_c:
        webbrowser.open("https://www.instagram.com")

    elif c.lower().startswith("play"):
        parts = c.lower().split()

        if len(parts) < 2:
            speak("Please tell me the song name.")
            return

        song = parts[1]

        if song in musicLibrary.music:
            link = musicLibrary.music[song]
            webbrowser.open(link)

        else:
            speak("Sorry, this song is not available in your music library.")

    elif "news" in lower_c:

        print("Getting news...")

        url = (f"https://newsapi.org/v2/everything?q=India&language=en&sortBy=publishedAt&pageSize=5&apiKey={newsapi}")

        r = requests.get(url, timeout=10)

        print("Status Code:", r.status_code)

        news_data = r.json()

        print("API Response:", news_data)

        if r.status_code == 200:

            articles = news_data.get("articles", [])

            print("Number of articles:", len(articles))

            if len(articles) == 0:
                speak("Sorry, I could not find any news.")
                return

            speak("Here are the latest news headlines.")

            for article in articles:

                title = article.get("title")

                if title:
                    print("News:", title)
                    speak(title)

        else:
            print("News API Error:", news_data)
            speak("Sorry, there is a problem with the news service.")

if __name__ == "__main__":
    speak("Initializing Jarvis....")

    while True:
        r = sr.Recognizer()

        try:

            with sr.Microphone() as source:
                print("Listening...")

                r.adjust_for_ambient_noise(source, duration=0.5)

                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio)

            print("You said:", word)

            if "jarvis" in word.lower():

                speak("Ya")

                with sr.Microphone() as source:
                    print("Jarvis Activated...")

                    r.adjust_for_ambient_noise(source, duration=0.5)

                    audio = r.listen(source, timeout=10, phrase_time_limit=5)

                command = r.recognize_google(audio)

                processCommand(command)

        except Exception as e:
            print(f"Error: {e}")
