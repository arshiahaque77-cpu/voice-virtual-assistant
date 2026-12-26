import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

load_dotenv()


def speak(text: str, voice_id: str | None = None, output_path: str | None = None) -> None:
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise RuntimeError("Missing ELEVENLABS_API_KEY in environment or .env")

    resolved_voice_id = voice_id or os.getenv("ELEVENLABS_VOICE_ID", "JBFqnCBsd6RMkjVDRZzb")
    client = ElevenLabs(api_key=api_key)

    audio = client.text_to_speech.convert(
        text=text,
        voice_id=resolved_voice_id,
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128",
    )

    if output_path:
        with open(output_path, "wb") as file:
            for chunk in audio:
                file.write(chunk)
    else:
        play(audio)