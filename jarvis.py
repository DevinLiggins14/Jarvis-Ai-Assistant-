# jarvis.py

import os
import sys
import json
import queue
import sounddevice as sd
import google.generativeai as genai
import requests
from vosk import Model, KaldiRecognizer
from elevenlabs import generate, play, set_api_key

# --- Import Configuration ---
try:
    import config
except ImportError:
    print("❌ Error: The 'config.py' file was not found.")
    print("Please create it and fill in your API keys and settings.")
    sys.exit(1)

# --- Configuration Validation ---
def validate_config():
    """Checks if all necessary configurations are set."""
    required_settings = [
        'GEMINI_API_KEY', 'ELEVENLABS_API_KEY', 'ELEVENLABS_VOICE_ID',
        'WAKE_WORD', 'VOSK_MODEL_PATH'
    ]
    missing_settings = [s for s in required_settings if not getattr(config, s, None)]
    if missing_settings:
        print(f"❌ Error: Missing required settings in config.py: {', '.join(missing_settings)}")
        sys.exit(1)
    
    if not os.path.exists(config.VOSK_MODEL_PATH):
        print(f"❌ Error: Vosk model path not found at '{config.VOSK_MODEL_PATH}'")
        print("Please download a model from https://alphacephei.com/vosk/models and update the path.")
        sys.exit(1)

validate_config()

# --- API Initialization ---
try:
    genai.configure(api_key=config.GEMINI_API_KEY)
    set_api_key(config.ELEVENLABS_API_KEY)
    generation_config = {"temperature": 0.7, "top_p": 1, "top_k": 1, "max_output_tokens": 2048}
    safety_settings = [
        {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
        {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
        {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
        {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
    ]
    model = genai.GenerativeModel(
        model_name="gemini-1.0-pro",
        generation_config=generation_config,
        safety_settings=safety_settings
    )
    convo = model.start_chat(history=[])
except Exception as e:
    print(f"❌ Error initializing APIs: {e}")
    sys.exit(1)

# --- Vosk Speech-to-Text Initialization ---
q = queue.Queue()

def audio_callback(indata, frames, time, status):
    """This is called (from a separate thread) for each audio block."""
    if status:
        print(status, file=sys.stderr)
    q.put(bytes(indata))

try:
    vosk_model = Model(config.VOSK_MODEL_PATH)
    recognizer = KaldiRecognizer(vosk_model, 16000)
except Exception as e:
    print(f"❌ Error initializing Vosk model: {e}")
    sys.exit(1)

# --- Core Functions ---
def send_telegram_message(message):
    """Sends a message to a Telegram chat if configured."""
    if hasattr(config, 'TELEGRAM_BOT_TOKEN') and hasattr(config, 'TELEGRAM_CHAT_ID'):
        if config.TELEGRAM_BOT_TOKEN and config.TELEGRAM_CHAT_ID:
            url = f"https://api.telegram.org/bot{config.TELEGRAM_BOT_TOKEN}/sendMessage"
            payload = {"chat_id": config.TELEGRAM_CHAT_ID, "text": message}
            try:
                requests.post(url, json=payload)
            except Exception as e:
                print(f"⚠️ Could not send Telegram message: {e}")

def speak(text):
    """Converts text to speech using ElevenLabs and plays it."""
    print(f"🔊 J.A.R.V.I.S.: {text}")
    send_telegram_message(f"J.A.R.V.I.S.: {text}")
    try:
        audio = generate(text=text, voice=config.ELEVENLABS_VOICE_ID)
        play(audio)
    except Exception as e:
        print(f"❌ Error during text-to-speech: {e}")

def get_gemini_response(prompt):
    """Sends prompt to Gemini and gets a response."""
    try:
        convo.send_message(prompt)
        return convo.last.text
    except Exception as e:
        print(f"❌ Error getting response from Gemini: {e}")
        return "I'm having trouble connecting to my core systems right now."

# --- Main Application Logic ---
def main():
    """The main loop of the application."""
    print("✅ J.A.R.V.I.S. is initialized. Listening for wake word...")
    
    with sd.RawInputStream(samplerate=16000, blocksize=8000, device=None, dtype='int16',
                           channels=1, callback=audio_callback):
        
        while True:
            data = q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                if config.WAKE_WORD in result.get("text", ""):
                    print("👂 Wake word detected! Listening for your command...")
                    speak("Yes, Sir?")
                    
                    # Listen for the command after the wake word
                    with q.mutex: q.queue.clear() # Clear the queue to remove wake word audio
                    
                    command_audio = b''
                    # A simple way to record for a few seconds
                    for _ in range(0, int(16000 / 8000 * 5)): # 5 seconds of recording
                        command_audio += q.get()
                    
                    if recognizer.AcceptWaveform(command_audio):
                        command_result = json.loads(recognizer.Result())
                        command_text = command_result.get("text", "").strip()
                        
                        if command_text:
                            print(f"💬 You: {command_text}")
                            send_telegram_message(f"User: {command_text}")
                            
                            # Get AI response and speak it
                            response = get_gemini_response(command_text)
                            speak(response)
                        else:
                            speak("I'm sorry, I didn't catch that. Please try again.")
                    
                    print("Listening for wake word again...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n🛑 J.A.R.V.I.S. shutting down. Goodbye, Sir.")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        sys.exit(1)
