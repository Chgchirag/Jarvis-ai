import speech_recognition as sr
import pyttsx3
import webbrowser
import subprocess
import os
import datetime
import time
import pyautogui
import psutil


# =====================================================
# JARVIS VOICE ENGINE
# =====================================================

engine = pyttsx3.init()

engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)


def speak(text):

    print("JARVIS:", text)

    engine.say(text)
    engine.runAndWait()


# =====================================================
# LISTEN
# =====================================================

recognizer = sr.Recognizer()


def listen():

    with sr.Microphone() as source:

        print("\n🎤 Listening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=0.3
        )

        try:

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

            print("Recognizing...")

            command = recognizer.recognize_google(
                audio,
                language="en-IN"
            )

            print("YOU:", command)

            return command.lower()

        except sr.WaitTimeoutError:

            return ""

        except sr.UnknownValueError:

            print("JARVIS: Sorry, I didn't understand.")

            return ""

        except sr.RequestError:

            speak("I cannot access the speech recognition service.")

            return ""


# =====================================================
# SYSTEM INFORMATION
# =====================================================

def system_info():

    cpu = psutil.cpu_percent(interval=1)

    ram = psutil.virtual_memory().percent

    battery = psutil.sensors_battery()

    speak(f"CPU usage is {cpu} percent.")

    speak(f"RAM usage is {ram} percent.")

    if battery:

        speak(
            f"Battery is at {battery.percent} percent."
        )


# =====================================================
# COMMAND PROCESSOR
# =====================================================

def process_command(command):

    # ---------------------------------------------
    # STOP
    # ---------------------------------------------

    if "stop jarvis" in command or "shutdown jarvis" in command:

        speak("Going offline, sir.")

        return False


    # ---------------------------------------------
    # TIME
    # ---------------------------------------------

    elif "time" in command:

        current_time = datetime.datetime.now().strftime(
            "%I:%M %p"
        )

        speak(f"The time is {current_time}.")


    # ---------------------------------------------
    # DATE
    # ---------------------------------------------

    elif "date" in command:

        today = datetime.datetime.now().strftime(
            "%A, %d %B %Y"
        )

        speak(f"Today is {today}.")


    # ---------------------------------------------
    # OPEN GOOGLE
    # ---------------------------------------------

    elif "open google" in command:

        speak("Opening Google.")

        webbrowser.open(
            "https://www.google.com"
        )


    # ---------------------------------------------
    # OPEN YOUTUBE
    # ---------------------------------------------

    elif "open youtube" in command:

        speak("Opening YouTube.")

        webbrowser.open(
            "https://www.youtube.com"
        )


    # ---------------------------------------------
    # SEARCH GOOGLE
    # ---------------------------------------------

    elif command.startswith("search"):

        search_text = command.replace(
            "search",
            "",
            1
        ).strip()

        if search_text:

            speak(
                f"Searching for {search_text}."
            )

            url = (
                "https://www.google.com/search?q="
                + search_text.replace(" ", "+")
            )

            webbrowser.open(url)


    # ---------------------------------------------
    # OPEN NOTEPAD
    # ---------------------------------------------

    elif "open notepad" in command:

        speak("Opening Notepad.")

        subprocess.Popen(
            ["notepad.exe"]
        )


    # ---------------------------------------------
    # OPEN CALCULATOR
    # ---------------------------------------------

    elif "open calculator" in command:

        speak("Opening calculator.")

        subprocess.Popen(
            ["calc.exe"]
        )


    # ---------------------------------------------
    # OPEN FILE EXPLORER
    # ---------------------------------------------

    elif "open file explorer" in command:

        speak("Opening File Explorer.")

        subprocess.Popen(
            ["explorer.exe"]
        )


    # ---------------------------------------------
    # OPEN VS CODE
    # ---------------------------------------------

    elif "open vs code" in command:

        speak("Opening Visual Studio Code.")

        subprocess.Popen(
            ["code"]
        )


    # ---------------------------------------------
    # SYSTEM INFORMATION
    # ---------------------------------------------

    elif (
        "system information" in command
        or "system status" in command
    ):

        speak("Checking system status.")

        system_info()


    # ---------------------------------------------
    # TYPE SOMETHING
    # ---------------------------------------------

    elif command.startswith("type"):

        text = command.replace(
            "type",
            "",
            1
        ).strip()

        if text:

            speak("Typing it now.")

            pyautogui.write(
                text,
                interval=0.03
            )


    # ---------------------------------------------
    # OPEN A WEBSITE
    # ---------------------------------------------

    elif "open website" in command:

        speak("Tell me the website.")

        website = listen()

        if website:

            if not website.startswith("http"):

                website = (
                    "https://"
                    + website
                )

            webbrowser.open(website)


    # ---------------------------------------------
    # UNKNOWN COMMAND
    # ---------------------------------------------

    else:

        speak(
            "I don't have that ability yet, sir."
        )


    return True


# =====================================================
# MAIN PROGRAM
# =====================================================

speak(
    "All systems are online. "
    "How can I help you?"
)


while True:

    command = listen()

    if command:

        # Optional wake word
        if "jarvis" in command:

            # Remove JARVIS from command
            command = command.replace(
                "jarvis",
                ""
            ).strip()

            if command:

                if not process_command(command):
                    break

            else:

                speak(
                    "Yes sir?"
                )

        else:

            print(
                "Waiting for the wake word..."
            )