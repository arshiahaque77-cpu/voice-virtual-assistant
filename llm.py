def generate_reply(prompt: str, history: list[dict[str, str]]) -> str:
    cleaned = prompt.strip()
    history.append({"role": "user", "content": cleaned})

    if not cleaned:
        reply = "I didn't catch that. Try asking a question or typing a message."
    elif cleaned.lower() in {"hi", "hello", "hey"}:
        reply = "Hey! I'm ready. Ask me anything or pass an audio file path to transcribe."
    else:
        reply = f"Heard you say: {cleaned}. Connect an LLM SDK in llm.py for open-ended answers."

    history.append({"role": "assistant", "content": reply})
    return reply