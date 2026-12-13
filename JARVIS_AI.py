import datetime
import os
import platform
import random
import subprocess
import urllib.parse
import webbrowser
import pyttsx3
import speech_recognition as sr

# --- Configuration ---
WAKE_WORD = "jarvis"
REQUIRE_WAKE_WORD = False  # Set to True if you want to say "Jarvis, open YouTube"
MUSIC_DIR = os.path.expanduser("~/Music")

APP_COMMANDS = {
    "notepad": {"Windows": ["notepad.exe"]},
    "calculator": {
        "Windows": ["calc.exe"],
        "Darwin": ["open", "-a", "Calculator"],
        "Linux": ["gnome-calculator"],
    },
    "browser": {
        "Windows": ["start", "chrome"],
        "Darwin": ["open", "-a", "Google Chrome"],
        "Linux": ["google-chrome"],
    },
}


def create_tts_engine() -> pyttsx3.Engine:
    """Create and configure the text-to-speech engine."""
    engine = pyttsx3.init()
    engine.setProperty("rate", 175)
    engine.setProperty("volume", 1.0)
    voices = engine.getProperty("voices")
    if voices:
        engine.setProperty("voice", voices[0].id)
    return engine


def speak(text: str) -> None:
    """Speak text aloud and print it to the console."""
    print(f"Jarvis: {text}")
    engine = create_tts_engine()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def listen(timeout: float = 5.0, phrase_time_limit: float = 7.0) -> str:
    """Listen via microphone and return lowercase recognized speech."""
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 0.8
    recognizer.dynamic_energy_threshold = True

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(
                source, timeout=timeout, phrase_time_limit=phrase_time_limit
            )
    except sr.WaitTimeoutError:
        return ""
    except OSError as exc:
        print(f"Microphone error: {exc}")
        speak("I could not access your microphone.")
        return ""

    try:
        text = recognizer.recognize_google(audio)
        cleaned = text.lower().strip()
        print(f"You: {text}")
        return cleaned
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Speech recognition service is unavailable right now.")
        return ""


def extract_command(raw_text: str) -> str | None:
    """Extract command if wake word is disabled or present."""
    if not raw_text:
        return None
    if not REQUIRE_WAKE_WORD:
        return raw_text
    if WAKE_WORD in raw_text:
        after_wake = raw_text.split(WAKE_WORD, 1)[1].strip(" ,.:!?")
        return after_wake if after_wake else "wake_ack"
    return None


def search_google(query: str) -> None:
    """Open a Google search for the given query."""
    clean_query = query.strip()
    if not clean_query:
        speak("What should I search for on Google?")
        clean_query = listen()
    if clean_query:
        speak(f"Searching Google for {clean_query}.")
        url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(clean_query)
        webbrowser.open(url)


def search_youtube(query: str) -> None:
    """Open YouTube or search YouTube for a query."""
    clean_query = query.strip()
    if not clean_query:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
        return
    speak(f"Searching YouTube for {clean_query}.")
    url = (
        "https://www.youtube.com/results?search_query="
        + urllib.parse.quote_plus(clean_query)
    )
    webbrowser.open(url)


def play_music() -> None:
    """Play a random audio file from MUSIC_DIR if available."""
    extensions = (".mp3", ".wav", ".m4a", ".flac", ".ogg")
    if not os.path.isdir(MUSIC_DIR):
        speak("I could not find your Music folder.")
        return

    tracks = [
        os.path.join(MUSIC_DIR, f)
        for f in os.listdir(MUSIC_DIR)
        if f.lower().endswith(extensions)
    ]
    if not tracks:
        speak("No audio files were found in your Music folder.")
        return

    chosen = random.choice(tracks)
    speak(f"Playing {os.path.basename(chosen)}.")
    system = platform.system()
    if system == "Windows":
        os.startfile(chosen)  # type: ignore[attr-defined]
    elif system == "Darwin":
        subprocess.Popen(["open", chosen])
    else:
        subprocess.Popen(["xdg-open", chosen])


def open_application(app_name: str) -> None:
    """Launch a configured desktop application for the current OS."""
    system = platform.system()
    entry = APP_COMMANDS.get(app_name)
    if not entry or system not in entry:
        speak(f"I do not have {app_name} configured for {system}.")
        return

    cmd = entry[system]
    speak(f"Opening {app_name}.")
    try:
        if system == "Windows" and cmd[0] == "start":
            os.system(" ".join(cmd))
        else:
            subprocess.Popen(cmd)
    except OSError:
        speak(f"Failed to open {app_name}.")


def shutdown_computer() -> None:
    """Ask for confirmation and shut down the computer."""
    speak("Are you sure you want to shut down the computer? Say yes to confirm.")
    reply = listen(timeout=6, phrase_time_limit=4)
    if reply not in {"yes", "yeah", "confirm", "shut down", "shutdown"}:
        speak("Shutdown cancelled.")
        return

    system = platform.system()
    speak("Shutting down the computer in 5 seconds.")
    if system == "Windows":
        os.system("shutdown /s /t 5")
    elif system in {"Darwin", "Linux"}:
        os.system("sudo shutdown -h +1")
    else:
        speak(f"Shutdown is not supported on {system}.")


def handle_command(command: str) -> bool:
    """Process a spoken command. Returns False when Jarvis should exit."""
    if command == "wake_ack":
        speak("Yes? How can I help?")
        return True

    if any(phrase in command for phrase in ["exit", "quit", "goodbye", "bye"]):
        speak("Goodbye. Have a great day.")
        return False

    if "hello" in command or "hi jarvis" in command or command == "hi":
        speak("Hello! How can I assist you?")
        return True

    if "time" in command:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {now}.")
        return True

    if "date" in command or "day today" in command:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {today}.")
        return True

    if "search google for" in command:
        search_google(command.split("search google for", 1)[1])
        return True

    if command.startswith("search "):
        search_google(command.removeprefix("search "))
        return True

    if "open youtube" in command:
        after = command.split("open youtube", 1)[1].strip()
        if after.startswith("and search for "):
            search_youtube(after.removeprefix("and search for "))
        elif after.startswith("for "):
            search_youtube(after.removeprefix("for "))
        else:
            search_youtube("")
        return True

    if "youtube" in command and ("play " in command or "search " in command):
        for sep in ["play ", "search "]:
            if sep in command:
                search_youtube(command.split(sep, 1)[1])
                return True

    if "play music" in command or "play a song" in command:
        play_music()
        return True

    if "open google" in command:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")
        return True

    for app_name in APP_COMMANDS:
        if f"open {app_name}" in command:
            open_application(app_name)
            return True

    if "shutdown" in command or "shut down" in command:
        shutdown_computer()
        return False

    speak("I heard you, but that command is not set up yet.")
    return True


def main() -> None:
    """Main listening loop for Jarvis."""
    speak("Jarvis online. Ready for your commands.")
    while True:
        raw_speech = listen()
        command = extract_command(raw_speech)
        if command is None:
            continue
        if not handle_command(command):
            break


if __name__ == "__main__":
    main()