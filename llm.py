def generate_reply(prompt: str, history: list[dict[str, str]]) -> str:
    cleaned = prompt.strip()
    history.append({"role": "user", "content": cleaned})

    if not cleaned:
        reply = "I didn't catch that. Try typing a message or 'audio:<path>'."
    elif cleaned.lower() in {"hi", "hello", "hey"}:
        reply = "Hey! Running in mock mode—ask me anything or test an audio path."
    else:
        turn = sum(1 for item in history if item["role"] == "assistant") + 1
        reply = f"(Turn {turn}) Mock reply to: {cleaned}"

    history.append({"role": "assistant", "content": reply})
    return reply