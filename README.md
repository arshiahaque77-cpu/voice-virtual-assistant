# Voice Virtual Assistant

A modular Python voice assistant powered by the **ElevenLabs API** for speech-to-text (Scribe) and text-to-speech playback, structured so each stage of the conversation loop can be tested and swapped independently.

## Features

- **Speech-to-Text (`stt.py`):** Transcribes audio files using ElevenLabs Scribe (`scribe_v2`).
- **Response Handler (`llm.py`):** Maintains conversation history across turns with a clean interface ready for any LLM SDK (Gemini, OpenAI, etc.).
- **Text-to-Speech (`tts.py`):** Synthesizes and plays spoken replies using ElevenLabs (`eleven_multilingual_v2`), with optional MP3 file export.
- **Interactive Loop (`main.py`):** Supports both typed messages and audio file inputs (`audio:<path>`) from the terminal.

## Project Structure

```text
voice-virtual-assistant/
├── main.py            # Conversation loop entry point
├── stt.py             # ElevenLabs speech-to-text module
├── llm.py             # Reply generation & conversation history
├── tts.py             # ElevenLabs text-to-speech module
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variable template
├── .gitignore         # Excludes .env, .venv/, and cache files
└── README.md
```
