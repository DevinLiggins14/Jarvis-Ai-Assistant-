# config.py

# --- API Keys ---
# Get your API key from https://aistudio.google.com/app/apikey
GEMINI_API_KEY = "PASTE_YOUR_GEMINI_API_KEY_HERE"

# Get your API key from https://elevenlabs.io/
ELEVENLABS_API_KEY = "PASTE_YOUR_ELEVENLABS_API_KEY_HERE"

# --- Voice Settings ---
# Find the Voice ID for your chosen voice on the ElevenLabs website
# For example, the ID for "Adam" is "pNInz6obpgDQGcFmaJgB"
ELEVENLABS_VOICE_ID = "pNInz6obpgDQGcFmaJgB" 

# --- Telegram Bot Settings (Optional) ---
# To enable Telegram notifications, create a bot by talking to @BotFather on Telegram
TELEGRAM_BOT_TOKEN = "PASTE_YOUR_TELEGRAM_BOT_TOKEN_HERE"
TELEGRAM_CHAT_ID = "PASTE_YOUR_TELEGRAM_CHAT_ID_HERE" # Get this by talking to @userinfobot

# --- Wake Word ---
# The word or phrase J.A.R.V.I.S. listens for.
WAKE_WORD = "jarvis"

# --- Vosk Model ---
# Path to your Vosk model folder.
# Download a model from: https://alphacephei.com/vosk/models
# A small model is usually sufficient for wake word detection.
# Example: "vosk-model-small-en-us-0.15"
VOSK_MODEL_PATH = "path/to/your/vosk-model"
