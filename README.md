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

> 💡 This project integrates best-in-class open-source and API-driven tools to create a conversational AI that is both highly functional and easy to customize.

---

## 🏗️ How It Works

The assistant operates in a continuous loop, bringing together several key technologies:

1.  **Wake Word Detection**: It passively listens for the wake word "Jarvis" using the offline `Vosk` engine.
2.  **Speech-to-Text (STT)**: Once activated, it records your command and uses `Vosk` to accurately transcribe your speech into text.
3.  **AI Core Brain**: The transcribed text is sent to the **Google Gemini API**, which generates a coherent and context-aware response.
4.  **Text-to-Speech (TTS)**: The response from Gemini is sent to the **ElevenLabs API** to synthesize high-quality, natural-sounding audio.
5.  **Audio Playback**: The generated audio is played back through your speakers, completing the conversational turn.

---

## 🔧 System Architecture

This diagram illustrates the flow of information through the J.A.R.V.I.S. system from user input to audio output.

<p align="center">
  <img src="https://github.com/user-attachments/assets/35534125-983f-4e6f-963d-423521b4a395" alt="J.A.R.V.I.S. Architecture Diagram"/>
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

## 🚀 Installation & Setup

Follow these steps to get your own J.A.R.V.I.S. instance running.

### 1. Prerequisites
- Python 3.9+
- A working microphone and speakers
- Git installed on your system

### 2. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/jarvis-project.git
cd jarvis-project
