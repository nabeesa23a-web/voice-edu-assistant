import win32com.client
import datetime
import sys
import os
import io
import wikipedia
import threading
import speech_recognition as sr
import time
import ctypes

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

sys.path.insert(0, os.path.dirname(__file__))
from qa_engine import get_answer, quiz

# ── Prevent laptop sleep ───────────────────────────────────
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002

def prevent_sleep():
    ctypes.windll.kernel32.SetThreadExecutionState(
        ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
    )

prevent_sleep()

# ── TTS ────────────────────────────────────────────────────
speaker = win32com.client.Dispatch("SAPI.SpVoice")
speaker.Rate = 0
speaker.Volume = 100
speak_lock = threading.Lock()

def speak(text):
    print(f"ASSISTANT: {text}")
    with speak_lock:
        try:
            speaker.Speak(text)
        except Exception as e:
            print(f"Speak error: {e}")
    time.sleep(0.3)

# ── Speech Recognition ─────────────────────────────────────
recognizer = sr.Recognizer()
recognizer.energy_threshold = 50
recognizer.pause_threshold = 1.5
recognizer.dynamic_energy_threshold = False
recognizer.non_speaking_duration = 0.5

is_camera_running = False
is_speaking = False

# ── Listen ─────────────────────────────────────────────────
first_listen = True

def listen():
    global first_listen
    while True:
        if is_camera_running:
            time.sleep(0.5)
            continue
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.3)
                if first_listen:
                    speak("I am listening. You can speak anytime.")
                    first_listen = False
                    time.sleep(1.5)
                print("Listening...")
                try:
                    audio = recognizer.listen(
                        source,
                        timeout=15,
                        phrase_time_limit=10
                    )
                    print("Processing...")
                    text = recognizer.recognize_google(audio, language="en-IN")
                    print(f"STUDENT SAID: {text}")
                    return text.lower()
                except sr.WaitTimeoutError:
                    print("Timeout — listening again silently")
                    continue
                except sr.UnknownValueError:
                    print("Could not understand — listening again")
                    continue
                except sr.RequestError:
                    speak("Internet connection error. Please check your connection.")
                    time.sleep(1)
                    continue
                except Exception as e:
                    print(f"Listen error: {e}")
                    continue
        except Exception as e:
            print(f"Mic error: {e}")
            time.sleep(1)
            continue


# ── Listen once for quiz ───────────────────────────────────
def listen_once():
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            print("Quiz listening...")
            time.sleep(1.5)
            try:
                audio = recognizer.listen(
                    source,
                    timeout=10,
                    phrase_time_limit=8
                )
                text = recognizer.recognize_google(audio, language="en-IN")
                print(f"STUDENT ANSWERED: {text}")
                return text.lower()
            except sr.WaitTimeoutError:
                return ""
            except sr.UnknownValueError:
                return ""
            except Exception as e:
                print(f"Listen once error: {e}")
                return ""
    except Exception as e:
        print(f"Mic error: {e}")
        return ""

# ── OCR engine runner ──────────────────────────────────────
def run_ocr_engine():
    global is_camera_running
    try:
        is_camera_running = True
        ocr_path = os.path.join(os.path.dirname(__file__), 'ocr_engine.py')
        with open(ocr_path, 'r') as f:
            code = f.read()
        exec(compile(code, ocr_path, 'exec'), {'__name__': '__main__'})
    except Exception as e:
        print(f"OCR error: {e}")
        speak("Camera error. Please try again.")
    finally:
        is_camera_running = False
        speak("Camera closed. Ready for your next question.")

# ── Command matcher ────────────────────────────────────────
def match_command(command):
    command = command.lower().strip()

    greet_words = ["hello", "hi", "hey", "start", "begin",
                   "good morning", "good afternoon", "good evening"]
    if any(w in command for w in greet_words):
        return "greet"

    exit_words = ["exit", "bye", "goodbye", "good bye", "close", "quit"]
    if any(w in command for w in exit_words):
        return "exit"

    camera_words = ["camera", "open camera", "cam", "photo", "picture"]
    if any(w in command for w in camera_words):
        return "camera"

    read_words = ["read", "read this", "read page", "scan"]
    if any(w in command for w in read_words):
        return "read"

    quiz_words = ["quiz", "test", "test me", "start quiz",
                  "quiz mode", "take quiz", "ask me", "question"]
    if any(w in command for w in quiz_words):
        return "quiz"

    repeat_words = ["repeat", "say again", "again", "tell again", "once more"]
    if any(w in command for w in repeat_words):
        return "repeat"

    time_words = ["time", "what time", "current time", "time now", "clock"]
    if any(w in command for w in time_words):
        return "time"

    date_words = ["date", "today", "what day", "which day", "what date"]
    if any(w in command for w in date_words):
        return "date"

    return "question"

# ── Command handler ────────────────────────────────────────
last_response = ""

def handle_command(command):
    global last_response, is_camera_running

    matched = match_command(command)
    print(f"MATCHED: {matched}")

    if matched == "greet":
        response = "Hello! I am your learning assistant. How can I help you today?"
        last_response = response
        speak(response)

    elif matched == "time":
        now = datetime.datetime.now().strftime("%I:%M %p")
        response = f"The current time is {now}"
        last_response = response
        speak(response)

    elif matched == "date":
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        response = f"Today is {today}"
        last_response = response
        speak(response)
    elif matched == "camera":
        if quiz.is_running:
            speak("Quiz is running. Please finish the quiz first. Say stop to end the quiz.")
        elif not is_camera_running:
            t = threading.Thread(target=run_ocr_engine)
            t.daemon = True
            t.start()
        else:
            speak("Camera is already open. Please wait.")

    elif matched == "read":
        if quiz.is_running:
            speak("Quiz is running. Please finish the quiz first. Say stop to end the quiz.")
        elif not is_camera_running:
            t = threading.Thread(target=run_ocr_engine)
            t.daemon = True
            t.start()
        else:
            speak("Camera is already open. Please wait.")


    elif matched == "repeat":
        if last_response:
            speak("Sure. Let me repeat that.")
            speak(last_response)
        else:
            speak("Nothing to repeat yet. Please ask a question first.")

    elif matched == "exit":
        speak("Goodbye! Keep learning. See you soon!")
        time.sleep(1)
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        sys.exit(0)

    elif matched == "quiz":
        if not quiz.is_running:
            t = threading.Thread(target=quiz.start, args=(speak, listen_once))
            t.daemon = True
            t.start()
        else:
            speak("Quiz is already running.")

    else:
        speak("Let me find the answer for you.")
        response = get_answer(command)
        try:
            print(f"ANSWER FOUND: {response}")
        except UnicodeEncodeError:
            print("ANSWER FOUND: [answer ready]")
        last_response = response
        speak(response)

# ── Main loop ──────────────────────────────────────────────
if __name__ == "__main__":
    speak("Welcome to Voice Learning Assistant!")
    time.sleep(0.3)
    speak("Say hello to start.")
    time.sleep(0.3)
    speak("Say open camera to use the camera.")
    time.sleep(0.3)
    speak("Say quiz to start a quiz.")
    time.sleep(0.3)
    speak("Say exit to close the app.")
    time.sleep(0.3)
    speak("I am ready.")
    time.sleep(1)
    while True:
        command = listen()
        if command:
            handle_command(command)