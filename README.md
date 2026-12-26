# Voice Virtual Assistant

A modular Python voice assistant built around a speech-to-text, reply-generation, and text-to-speech pipeline. It defaults to a **zero-key mock mode** so you can run and test the full loop locally without API billing, while keeping an opt-in **ElevenLabs live mode** behind an environment flag.

## Modes

- **Mock Mode (Default):** Simulates STT (`stt.py`) and TTS (`tts.py`) outputs with zero API keys required.
- **Live Mode (Opt-In):** Set `ASSISTANT_MODE=live` and provide `ELEVENLABS_API_KEY` in `.env` to use ElevenLabs Scribe (`scribe_v2`) for transcription and ElevenLabs TTS (`eleven_multilingual_v2`) for audio playback.

## Features

- **Speech-to-Text (`stt.py`):** Returns simulated transcripts in mock mode, or transcribes audio files via ElevenLabs Scribe in live mode.
- **Response Handler (`llm.py`):** Maintains conversation history across turns with a clean interface ready for any LLM SDK.
- **Text-to-Speech (`tts.py`):** Prints mock playback logs (or writes mock text output) in mock mode, or synthesizes/plays MP3 audio via ElevenLabs in live mode.
- **Interactive Loop (`main.py`):** Supports typed prompts, `audio:<path>` inputs, `/reset` to clear history, and `exit` / `quit`.

## Project Structure

```text
voice-virtual-assistant/
├── main.py            # Conversation loop entry point
├── stt.py             # Speech-to-text module (mock + ElevenLabs)
├── llm.py             # Reply generation & conversation history
├── tts.py             # Text-to-speech module (mock + ElevenLabs)
├── requirements.txt   # Python dependencies
├── .env.example       # Environment variable template
├── .gitignore         # Excludes .env, .venv/, and cache files
└── README.md
```

Setup

1. Create and activate a virtual environment (Windows PowerShell)
   PowerShell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt

2. Configure environment variables
   Copy .env.example to .env:

PowerShell
Copy-Item .env.example .env
Default .env.example values:

Code snippet
ASSISTANT_MODE=mock
ELEVENLABS_API_KEY=
ELEVENLABS_VOICE_ID=JBFqnCBsd6RMkjVDRZzb
(Note: .env is ignored by Git via .gitignore so secrets are never committed.)

Usage
Run the assistant:

PowerShell
py main.py
Inside the prompt:

Type any message to test history and mock TTS output.

Type audio:path/to/file.mp3 (or .wav) to test the STT-to-reply-to-TTS flow.

Type /reset to clear conversation history.

Type exit or quit to stop.
