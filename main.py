import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import sounddevice as sd
import soundfile as sf
import tempfile

# Initialize the recognizer and TTS engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    """Speak out the provided text."""
    engine.say(text)
    engine.runAndWait()

def listen(duration=5, fs=44100):
    """
    Listen to the microphone using sounddevice instead of PyAudio.
    duration: seconds to record
    fs: sample rate
    """
    speak("Listening...")
    print("Recording for {} seconds...".format(duration))
    
    try:
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
        sd.wait()  # Wait until recording is finished
        # Save recording to temporary WAV file
        with tempfile.NamedTemporaryFile(suffix=".wav") as temp_audio:
            sf.write(temp_audio.name, recording, fs)
            with sr.AudioFile(temp_audio.name) as source:
                audio_data = recognizer.record(source)
                command = recognizer.recognize_google(audio_data).lower()
                print(f"You said: {command}")
                return command
    except sr.UnknownValueError:
        speak("Sorry, I didn’t catch that. Please repeat.")
        return ""
    except sr.RequestError:
        speak("Sorry, I’m having trouble connecting to the speech service.")
        return ""
    except Exception as e:
        print("Error:", e)
        speak("Sorry, I couldn't access the microphone.")
        return ""

def process_command(command):
    """Handle recognized voice commands."""
    if "hello" in command:
        speak("Hello there! How can I help you today?")
    
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}")
    
    elif "date" in command:
        today_date = datetime.datetime.now().strftime("%B %d, %Y")
        speak(f"Today's date is {today_date}")
    
    elif "search" in command:
        speak("What would you like to search for?")
        query = listen()
        if query:
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            speak(f"Here are the search results for {query}")
    
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        exit()
    
    else:
        speak("I'm not sure how to do that yet, but I’m learning!")

# Main loop
if __name__ == "__main__":
    speak("Hi! I'm your voice assistant. Say 'Hello' to start.")
    while True:
        command = listen()
        if command:
            process_command(command)
