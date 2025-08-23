<table>
  <tr>
    <td><h1>J.A.R.V.I.S. - Personal Voice Assistant</h1></td>
    <td align="right">
      <img src="https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg" alt="Python" width="60" height="60"/>
<img width="60" height="60" alt="image" src="https://github.com/user-attachments/assets/2e183c51-008c-41fe-879a-06091af4966d" />
   <img width="60" height="60" alt="image" src="https://github.com/user-attachments/assets/18f25b25-247d-4aa3-954c-38a12b557c51" />
    </td> 
  </tr>
</table>



<p align="center">
<img src="https://c.tenor.com/LIJdDl5i8VQAAAAC/tony-stark-jarvis.gif" alt="Tony Stark interacting with the J.A.R.V.I.S. interface" width="500"/>
</p>


---

## 🧠 What is J.A.R.V.I.S.?

**J.A.R.V.I.S.** is a modular and powerful personal voice assistant built in **Python**, inspired by the iconic AI from Iron Man. It listens for a wake word, transcribes your speech to text, uses a powerful Large Language Model for intelligent responses, and speaks back with a high-quality, realistic voice.

> 💡 This project integrates open-source and API-driven tools to create a conversational AI with Telegram integration that is both highly functional and easy to customize. 

---

## 🏗️ How It Works

The assistant operates in a continuous loop, bringing together several key technologies:

1.  **Wake Word Detection**: It passively listens for the wake word "Jarvis" using the offline `Vosk` engine.
2.  **Speech-to-Text (STT)**: Once activated, it records your command and uses `Vosk` to accurately transcribe your speech into text.
3.  **AI Core Brain**: The transcribed text is sent to the **Google Gemini API**, which generates a coherent and context-aware response.
4.  **Text-to-Speech (TTS)**: The response from Gemini is sent to the **ElevenLabs API** to synthesize high-quality, natural-sounding audio.
5.  **Audio Playback**: The generated audio is played back through your speakers, completing the conversational turn.

---

##  System Architecture

This diagram illustrates the flow of information through the J.A.R.V.I.S. system from user input to audio output.

<p align="center">
   <img src="./assets/jarvis-architecture.svg" alt="J.A.R.V.I.S. Architecture & Data Flow Diagram"/>
</p>

---

## ✨ Core Features

|   **Feature**               | ⚙️ **Description** |
|-----------------------------|------------------------------------|
| **Offline Wake Word** | Uses the lightweight Vosk engine for reliable wake word detection without an internet connection. |
| **High-Accuracy Transcription** | Provides robust speech-to-text capabilities, also powered by Vosk. |
| **Advanced AI Reasoning** | Leverages the Google Gemini API for complex question-answering, conversation, and task execution. |
| **Studio-Quality Voice** | Integrates the ElevenLabs API for incredibly realistic and expressive voice output. |
| **Modular & Extendable** | The code is structured to make it easy to add new commands, skills, or even swap out core components. |

---

##  Installation & Setup

Follow these steps to get your own J.A.R.V.I.S. instance running.

### 1. Prerequisites
- Python 3.9+
- A working microphone and speakers
- Git installed on your system

### 2. Clone the Repository
```bash
git clone https://github.com/DevinLiggins14/Jarvis-Ai-Assistant.git
cd Jarvis-Ai-Assistant
```

### 3. Set Up a Virtual Environment
It is highly recommended to use a virtual environment to manage dependencies.

```bash
# Create the virtual environment
python -m venv venv

# Activate it
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 4. Install the dependencies 
Install all the required Python packages using the requirements.txt file
```bash 
pip install -r requirements.txt
```

### 5. Configure API keys and Settings
You will need API keys for Google Gemini and ElevenLabs, as well as setup details for Telegram.

Create a new file in the project root named config.py.
Copy the code below into your config.py file and fill in your secret keys and IDs.

```Bash
# config.py

# --- API Keys ---
# Get your API key from https://aistudio.google.com/app/apikey
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"

# Get your API key from https://elevenlabs.io/
ELEVENLABS_API_KEY = "YOUR_ELEVENLABS_API_KEY_HERE"

# --- Voice Settings ---
# Find the Voice ID for your chosen voice on the ElevenLabs website
ELEVENLABS_VOICE_ID = "YOUR_VOICE_ID_HERE" 

# --- Telegram Bot Settings ---
# To enable Telegram notifications, create a bot by talking to @BotFather on Telegram
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"
TELEGRAM_CHAT_ID = "YOUR_TELEGRAM_CHAT_ID_HERE" # Get this by talking to @userinfobot
```

### 6. Protect your keys!
Add your config.py file to .gitignore to ensure you never accidentally commit your secret keys to GitHub.
```bash
echo "config.py" >> .gitignore
git add .gitignore
git commit -m "feat: Add config.py to gitignore"
```

### 7. Usage 
With your virtual environment activated and your config.py file configured, you can now run the assistant:
```bash 
python jarvis.py
```
The script will initialize, and you will see a message indicating that J.A.R.V.I.S. is listening. Say the wake word "Jarvis" followed by your command in the flask UI. For telegram the text and voice messages are ready as soon as the script has started.

![photo_2025-08-23_17-07-15](https://github.com/user-attachments/assets/51fb1473-195d-466d-a59a-e869679a5ae0)

<img width="389" height="980" alt="image" src="https://github.com/user-attachments/assets/d47f4ebd-30b6-4e69-96bb-1a7f8d5aaea2" />


### 8.  Extending J.A.R.V.I.S. with custom commands 
To add a new custom command, you can edit the main loop in jarvis.py. Here is a simple example of how to add a command to tell you a joke:

```bash
# Inside the main loop in jarvis.py, after transcription...

if "joke" in command.lower():
    # A specific prompt for the AI
    joke_prompt = "Tell me a short, clever joke."
    
    # Get the response from Gemini
    response_text = get_gemini_response(joke_prompt)
    
    # Speak the response
    speak(response_text)
    
    # Optionally, send it to Telegram
    send_telegram_message(f"Here's a joke for you: {response_text}")
    
    continue # Skip the rest of the loop and listen again
``` 
