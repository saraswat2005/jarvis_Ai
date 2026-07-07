import sounddevice as sd
import scipy.io.wavfile as wavfile
import whisper
import pyttsx3
import webbrowser
import datetime
import wikipedia
import pyjokes
import pywhatkit
import os

# -------------------------
# Load Whisper Model
# -------------------------
print("Loading AI Model...")
model = whisper.load_model("base")
print("Jarvis Ready!")

# -------------------------
# Text To Speech
# -------------------------
engine = pyttsx3.init()

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)


def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


# -------------------------
# Speech To Text
# -------------------------
def listen():

    input("\nPress ENTER and then speak...")

    print("🎤 Listening...")

    fs = 16000
    duration = 4

    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    wavfile.write("voice.wav", fs, recording)

    result = model.transcribe(
        "voice.wav",
        fp16=False
    )

    command = result["text"].lower().strip()

    print("You:", command)

    return command


# -------------------------
# Greeting
# -------------------------

hour = datetime.datetime.now().hour

if hour < 12:
    speak("Good Morning Shubham")
elif hour < 18:
    speak("Good Afternoon Shubham")
else:
    speak("Good Evening Shubham")

speak("I am Jarvis. How can I help you?")


# -------------------------
# Main Loop
# -------------------------

while True:

    command = listen()

    if command == "":
        continue

    print("Recognized:", command)

    # ---------------- YouTube ----------------
    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    # ---------------- Google ----------------
    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    # ---------------- ChatGPT ----------------
    elif "chatgpt" in command:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    # ---------------- Time ----------------
    elif "time" in command:
        current = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current}")

    # ---------------- Date ----------------
    elif "date" in command:
        current = datetime.datetime.now().strftime("%d %B %Y")
        speak(current)

    # ---------------- Joke ----------------
    elif "joke" in command:
        joke = pyjokes.get_joke()
        speak(joke)

    # ---------------- Wikipedia ----------------
    elif "wikipedia" in command:

        speak("Tell me the topic.")

        topic = listen()

        try:
            result = wikipedia.summary(topic, sentences=2)
            print(result)
            speak(result)

        except Exception:
            speak("Sorry, I could not find anything.")

    # ---------------- Play Song ----------------
    elif command.startswith("play"):

        song = command.replace("play", "").strip()

        if song:
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)
        else:
            speak("Please tell me the song name.")

    # ---------------- Exit ----------------
    elif any(word in command for word in [
        "exit",
        "quit",
        "stop",
        "terminate",
        "close",
        "bye",
        "goodbye"
    ]):

        speak("Goodbye Shubham. Have a nice day!")

        if os.path.exists("voice.wav"):
            os.remove("voice.wav")

        break

    # ---------------- Unknown ----------------
    else:
        speak("Sorry, I didn't understand that command.")