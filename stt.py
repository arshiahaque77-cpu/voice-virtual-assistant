import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()


def transcribe_file(audio_path: str, model_id: str = "scribe_v2") -> str:
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise RuntimeError("Missing ELEVENLABS_API_KEY in environment or .env")

    client = ElevenLabs(api_key=api_key)
    with open(audio_path, "rb") as audio_file:
        transcript = client.speech_to_text.convert(
            file=audio_file,
            model_id=model_id,
        )

    return getattr(transcript, "text", str(transcript)).strip()