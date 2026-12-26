import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


def transcribe_file(audio_path: str, model_id: str = "scribe_v2") -> str:
    mode = os.getenv("ASSISTANT_MODE", "mock").strip().lower()
    api_key = os.getenv("ELEVENLABS_API_KEY", "").strip()
    path = Path(audio_path)

    if mode != "live" or not api_key:
        stem = path.stem.replace("_", " ").replace("-", " ").strip() or "sample audio"
        return f"[MOCK STT] Simulated transcript from '{path.name}' ({stem})"

    from elevenlabs.client import ElevenLabs

    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    client = ElevenLabs(api_key=api_key)
    with path.open("rb") as audio_file:
        transcript = client.speech_to_text.convert(
            file=audio_file,
            model_id=model_id,
        )

    return getattr(transcript, "text", str(transcript)).strip()