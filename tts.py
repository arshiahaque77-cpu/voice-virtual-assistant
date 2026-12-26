import os
from dotenv import load_dotenv

load_dotenv()


def speak(text: str, voice_id: str | None = None, output_path: str | None = None) -> str:
    mode = os.getenv("ASSISTANT_MODE", "mock").strip().lower()
    api_key = os.getenv("ELEVENLABS_API_KEY", "").strip()
    resolved_voice_id = (voice_id or os.getenv("ELEVENLABS_VOICE_ID") or "JBFqnCBsd6RMkjVDRZzb").strip()

    if mode != "live" or not api_key:
        status = f"[MOCK TTS | voice={resolved_voice_id}] {text}"
        if output_path:
            with open(output_path, "w", encoding="utf-8") as file:
                file.write(status + "\n")
        print(status)
        return status

    from elevenlabs.client import ElevenLabs
    from elevenlabs.play import play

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

    return f"[LIVE TTS | voice={resolved_voice_id}] {text}"