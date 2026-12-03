from src.genai.chat import load_system_prompt
from src.genai.config import client, MODEL

QUESTION = "My package arrived damaged. What do I do?"

system_message = {"role": "system", "content": load_system_prompt()}

# Version A: zero-shot (no examples)
zero_shot = [system_message, {"role": "user", "content": QUESTION}]

# Version B: few-shot (two worked examples before the real question)
few_shot = [
    system_message,
    {"role": "user", "content": "I received the wrong item."},
    {"role": "assistant", "content": "I'm sorry about that mix-up! Please keep the item and contact our support team with your order number so they can arrange a replacement. Is there anything else I can help with?"},
    {"role": "user", "content": "My parcel is late."},
    {"role": "assistant", "content": "Sorry for the wait! I can't check delivery details yet, so please contact our support team with your order number. Is there anything else I can help with?"},
    {"role": "user", "content": QUESTION},
]


def ask(messages):
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.3,
    )
    return response.choices[0].message.content


print("=== ZERO-SHOT ===")
print(ask(zero_shot))
print()
print("=== FEW-SHOT ===")
print(ask(few_shot))
