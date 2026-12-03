import time

from src.genai.chat import load_system_prompt, trim_history
from src.genai.config import client, MODEL

QUESTIONS = [
    "What kinds of products does ShopSmart sell?",
    "I need something for dry skin. What do you suggest?",
    "And what should I look for in a shampoo?",
    "Is it better to buy small bottles or large ones?",
    "How should I store these products?",
    "Can you remind me what I asked you first?",
]


def run_conversation(trim):
    """Ask the six questions in one conversation. Return the tokens sent each turn, and the last reply."""
    messages = [{"role": "system", "content": load_system_prompt()}]
    tokens_sent = []
    reply = ""
    for question in QUESTIONS:
        messages.append({"role": "user", "content": question})
        response = client.chat.completions.create(model=MODEL, messages=messages, temperature=0.3)
        tokens_sent.append(response.usage.prompt_tokens)  # how many tokens we sent this turn
        reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": reply})
        if trim:
            messages = trim_history(messages, max_messages=4)  # keep only the last 4 messages
        time.sleep(1)  # be gentle with the free tier's rate limit
    return tokens_sent, reply


full_tokens, full_reply = run_conversation(trim=False)
trimmed_tokens, trimmed_reply = run_conversation(trim=True)

print("turn | tokens sent, keeping everything | tokens sent, keeping the last 4 messages")
print("-----|---------------------------------|---------------------------------------")
for turn, (full, trimmed) in enumerate(zip(full_tokens, trimmed_tokens), start=1):
    print(f"{turn:>4} | {full:>31} | {trimmed:>39}")

print()
print('Last question: "Can you remind me what I asked you first?"')
print("Answer when everything was kept:  ", full_reply[:300].replace("\n", " "))
print("Answer when only 4 messages kept: ", trimmed_reply[:300].replace("\n", " "))
