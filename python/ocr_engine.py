import cv2
import pytesseract
import numpy as np
import win32com.client
import time
import ctypes


# Prevent screen from turning off
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002

def prevent_sleep():
    ctypes.windll.kernel32.SetThreadExecutionState(
        ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED
    )

def allow_sleep():
    ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)

# ── Tesseract path ─────────────────────────────────────────
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# ── TTS ────────────────────────────────────────────────────
speaker = win32com.client.Dispatch("SAPI.SpVoice")

def speak(text):
    print(f"ASSISTANT: {text}")
    try:
        speaker.Speak(text)
    except Exception as e:
        print(f"Speak error: {e}")

# ── Camera ─────────────────────────────────────────────────
camera = None
last_instruction = ""
last_instruction_time = 0
INSTRUCTION_COOLDOWN = 5

def open_camera():
    global camera
    try:
        camera = cv2.VideoCapture(0)
        if not camera.isOpened():
            speak("Camera could not be opened. Please check your camera.")
            return False
        # Set higher resolution
        camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        speak("Camera is now open.")
        time.sleep(0.5)
        speak("Please show your book or object in front of the camera.")
        time.sleep(0.5)
        speak("I will guide you to position it correctly.")
        return True
    except Exception as e:
        print(f"Camera error: {e}")
        speak("Camera error. Please try again.")
        return False

def close_camera():
    global camera
    if camera:
        camera.release()
        camera = None
    cv2.destroyAllWindows()
    time.sleep(0.5)
    speak("Camera closed.")
    close_camera()
    
    # Allow screen off again
    allow_sleep()


# ── Simple framing check — very relaxed ───────────────────
def check_framing(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Only check brightness — most important
    brightness = gray.mean()
    if brightness < 35:
        return "too_dark"
    if brightness > 235:
        return "too_bright"

    # Blur check — very lenient
    blur = cv2.Laplacian(gray, cv2.CV_64F).var()
    if blur < 20:
        return "too_far"

    # Always good if brightness and blur ok
    # Skip position check — too many false positives
    return "good"

# ── Give instruction with cooldown ────────────────────────
def give_instruction(status):
    global last_instruction, last_instruction_time
    now = time.time()

    if status == last_instruction and (now - last_instruction_time) < INSTRUCTION_COOLDOWN:
        return

    last_instruction = status
    last_instruction_time = now

    messages = {
        "too_dark": "It is too dark. Please move to a brighter area.",
        "too_bright": "Too much light. Please reduce brightness.",
        "too_far": "Please come closer to the object.",
    }

    if status in messages:
        speak(messages[status])

# ── Real-time guidance and auto capture ───────────────────
def realtime_guidance_and_capture():
    global camera

    if not camera:
        speak("Camera is not open.")
        return None

    speak("Checking your position now. Please hold the object steady.")
    good_count = 0

    while True:
        ret, frame = camera.read()
        if not ret:
            speak("Cannot read camera. Please try again.")
            return None

        status = check_framing(frame)
        print(f"Status: {status} | Good: {good_count}")

        if status == "good":
            good_count += 1
            if good_count == 1:
                speak("Good. Keep it steady.")
            if good_count >= 8:
                # Save high quality snapshot
                cv2.imwrite("snapshot.jpg", frame)
                speak("Perfect position. Image captured.")
                time.sleep(0.3)
                return frame
        else:
            good_count = 0
            give_instruction(status)

        time.sleep(0.15)

# ── OCR — multiple methods try pannuvom ───────────────────
def extract_text(frame):
    try:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Method — scaled up, simple threshold
        scaled = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        
        config = '--oem 3 --psm 6'
        text = pytesseract.image_to_string(scaled, lang='eng', config=config)
        text = ' '.join(text.split()).strip()
        print(f"RAW OCR: {text}")

        if not text:
            return ""

        # Clean garbage — keep only real words
        words = text.split()
        clean_words = []
        for word in words:
            # Keep word only if it has mostly letters
            letters = sum(1 for c in word if c.isalpha())
            if len(word) > 0 and letters / len(word) > 0.6 and len(word) >= 2:
                clean_words.append(word)

        clean = ' '.join(clean_words)
        print(f"CLEAN OCR: {clean}")

        # Need at least 5 real words
        if len(clean_words) < 5:
            return ""

        return clean

    except Exception as e:
        print(f"OCR error: {e}")
        return ""


# ── Object description ─────────────────────────────────────
def describe_object(frame):
    try:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        hue = hsv[:, :, 0].mean()
        saturation = hsv[:, :, 1].mean()

        if saturation < 40:
            brightness = gray.mean()
            if brightness > 180:
                color = "white or light colored"
            elif brightness < 80:
                color = "black or dark colored"
            else:
                color = "gray colored"
        elif hue < 15 or hue > 165:
            color = "red"
        elif hue < 35:
            color = "orange or yellow"
        elif hue < 85:
            color = "green"
        elif hue < 130:
            color = "blue"
        else:
            color = "purple or pink"

        edges = cv2.Canny(gray, 50, 150)
        contours, _ = cv2.findContours(
            edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )
        valid = [c for c in contours if cv2.contourArea(c) > 500]

        if not valid:
            return "I see a plain surface. Please show an object or book more clearly."
        elif len(valid) == 1:
            return f"I can see one object. It appears to be {color} in color."
        else:
            return f"I can see multiple objects. The main object appears to be {color} in color."

    except Exception as e:
        print(f"Describe error: {e}")
        return "I could not analyse the image. Please try again."

# ── Full camera flow ───────────────────────────────────────
def run_camera_flow():
    # Prevent screen off during camera
    prevent_sleep()
    
    success = open_camera()
    if not success:
        allow_sleep()
        return

    time.sleep(1)

    frame = realtime_guidance_and_capture()
    if frame is None:
        close_camera()
        return

    time.sleep(0.5)
    speak("Analysing the image. Please wait.")

    text = extract_text(frame)

    if text and len(text.strip()) > 5:
        speak("I found text. Let me read it for you.")
        time.sleep(0.3)
        speak(text)
    else:
        speak("No text found. Let me describe what I see.")
        description = describe_object(frame)
        speak(description)

    time.sleep(0.5)
    speak("Camera closed.")
    close_camera()

# ── Main test ──────────────────────────────────────────────
if __name__ == "__main__":
    run_camera_flow()