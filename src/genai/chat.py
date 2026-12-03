from pathlib import Path

from src.genai.config import client, MODEL

PROMPT_PATH = Path(__file__).parent / "prompts" / "shopsmart_system.txt"
MAX_MESSAGES = 10  # how many past messages (not counting the system prompt) we keep


def load_system_prompt():
    return PROMPT_PATH.read_text(encoding="utf-8").strip()


def trim_history(messages, max_messages=MAX_MESSAGES):
    """Keep the system prompt plus only the most recent messages."""
    system_message = messages[0]
    recent = messages[1:][-max_messages:]
    return [system_message] + recent


def chat_turn(messages, user_input):
    """Add the user's message, ask the model, add the reply, and return the reply text."""
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.3,
    )
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    return reply


def main():
    messages = [{"role": "system", "content": load_system_prompt()}]
    print("ShopSmart Assistant is ready. Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if not user_input:
            continue

        reply = chat_turn(messages, user_input)
        print(f"\nAssistant: {reply}\n")

        messages = trim_history(messages)  # keep the history from growing forever


if __name__ == "__main__":
    main()
