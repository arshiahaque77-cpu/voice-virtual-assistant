from llm import generate_reply
from stt import transcribe_file
from tts import speak


def main() -> None:
    history: list[dict[str, str]] = []
    print("Voice Virtual Assistant (mock mode by default). Type a message, 'audio:<path>', '/reset', or 'exit'.")

    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue

        cmd = user_input.lower()
        if cmd in {"exit", "quit"}:
            print("Goodbye.")
            break
        if cmd == "/reset":
            history.clear()
            print("Conversation history cleared.")
            continue

        if user_input.startswith("audio:"):
            audio_path = user_input.removeprefix("audio:").strip()
            transcript = transcribe_file(audio_path)
            print(f"Transcript: {transcript}")
        else:
            transcript = user_input

        reply = generate_reply(transcript, history)
        print(f"Assistant: {reply}")
        speak(reply)


if __name__ == "__main__":
    main()