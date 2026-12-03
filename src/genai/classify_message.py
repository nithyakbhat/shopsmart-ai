import json

from src.genai.config import client, MODEL

CLASSIFIER_PROMPT = """You classify customer support messages for an online store.
Reply with ONLY a JSON object, with no extra text, in exactly this shape:
{"intent": "<one of: order_status, return_refund, product_question, complaint, other>",
 "urgency": "<one of: low, medium, high>",
 "summary": "<a summary of the message in 10 words or fewer>"}"""

REQUIRED_KEYS = {"intent", "urgency", "summary"}


def parse_json(text):
    """Turn the model's reply into a Python dictionary."""
    text = text.strip()
    if text.startswith("```"):  # models sometimes wrap JSON in a code fence
        text = text.strip("`").strip()
        if text.lower().startswith("json"):
            text = text[4:].strip()
    data = json.loads(text)
    missing = REQUIRED_KEYS - set(data)
    if missing:
        raise ValueError(f"Missing keys: {missing}")
    return data


def classify(message):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": CLASSIFIER_PROMPT},
            {"role": "user", "content": message},
        ],
        temperature=0,
    )
    return parse_json(response.choices[0].message.content)


if __name__ == "__main__":
    test_messages = [
        "Where is my order? It was supposed to arrive yesterday.",
        "I want to return the shampoo I bought, it gave me a rash.",
        "Does the dish soap come in a lemon scent?",
        "This is the third time my delivery has been late. I am very unhappy!",
        "Do you sell furniture?",
    ]
    for message in test_messages:
        try:
            result = classify(message)
            print(f"{message}\n  -> {result}\n")
        except (ValueError, json.JSONDecodeError) as error:
            print(f"{message}\n  -> Could not read the reply as JSON ({error})\n")
