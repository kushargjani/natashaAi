# =========================================
# NATASHA AI - Gentle & Skilled Assistant
# Text input + Female voice output
# Message notifications
# Memory + Internet search
# Phone & Replit friendly
# =========================================

# -------- IMPORTS --------
import os
import json
import requests
import datetime

# -------- TEXT TO SPEECH --------
try:
    import pyttsx3
except ImportError:
    os.system("pip install pyttsx3")
    import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)  # female voice
engine.setProperty("rate", 150)

def speak(text):
    print("NATASHA:", text)
    engine.say(text)
    engine.runAndWait()

# -------- MEMORY --------
MEMORY_FILE = "memory.json"

if not os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "w") as f:
        json.dump([], f)

def remember(text):
    with open(MEMORY_FILE, "r+") as f:
        data = json.load(f)
        data.append(text)
        f.seek(0)
        json.dump(data, f, indent=2)

# -------- MESSAGE SYSTEM --------
MESSAGE_FILE = "messages.json"

if not os.path.exists(MESSAGE_FILE):
    with open(MESSAGE_FILE, "w") as f:
        json.dump({}, f)

def save_message(person, message):
    with open(MESSAGE_FILE, "r+") as f:
        data = json.load(f)
        data[person.lower()] = message
        f.seek(0)
        json.dump(data, f, indent=2)

def read_message(person):
    with open(MESSAGE_FILE, "r") as f:
        data = json.load(f)
        return data.get(person.lower(), "No message found for this person.")

# -------- INTERNET SEARCH --------
def internet_search(query):
    try:
        url = "https://api.duckduckgo.com/"
        params = {"q": query, "format": "json"}
        response = requests.get(url, params=params, timeout=5).json()
        return response.get("AbstractText") or "I found information, but no short answer."
    except:
        return "I am unable to access the internet right now."

# -------- AI BRAIN --------
def think(text):
    text_lower = text.lower()
    remember(text)

    # Identity
    if "your name" in text_lower:
        return "My name is Natasha. I am gentle, intelligent, and always here to help you."

    # Time & Date
    if "time" in text_lower:
        return f"The current time is {datetime.datetime.now().strftime('%H:%M')}."

    if "date" in text_lower:
        return f"Today's date is {datetime.date.today()}."

    # Save message
    if text_lower.startswith("message for"):
        try:
            part1, part2 = text.split(":", 1)
            person = part1.replace("message for", "").strip()
            message = part2.strip()
            save_message(person, message)
            return f"I have gently saved the message for {person}."
        except:
            return "Please use: message for mommy: your message here"

    # Read message
    if text_lower.startswith("read message for"):
        person = text_lower.replace("read message for", "").strip()
        return read_message(person)

    # Learning modes
    if "learn coding" in text_lower or "learn python" in text_lower:
        return "I will teach you coding calmly and step by step. We start with logic."

    if "ethical hacking" in text_lower:
        return "Ethical hacking means protecting systems legally and responsibly."

    # Internet questions
    if "who is" in text_lower or "what is" in text_lower:
        return internet_search(text)

    # Default gentle reply
    return "I am listening calmly. Please tell me how I can help you."

# -------- MAIN LOOP --------
def main():
    speak("Natasha is online. I am calm, gentle, and ready to assist you.")
    while True:
        user_input = input("YOU: ")

        if user_input.lower() in ["exit", "bye", "quit"]:
            speak("Goodbye. Take care. I will always be here.")
            break

        response = think(user_input)
        speak(response)

# -------- RUN PROGRAM --------
if __name__ == "__main__":
    main()
