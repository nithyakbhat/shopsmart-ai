from pathlib import Path

from src.genai.chat import trim_history
from src.genai.config import client, MODEL
from src.genai.rag import MAX_DISTANCE, retrieve

PROMPT_PATH = Path(__file__).parent / "prompts" / "shopsmart_rag_system.txt"


def build_context(chunks):
    """Join the retrieved chunks into one block of text, each labelled with its section title."""
    return "\n\n".join(f"[{chunk['title']}]\n{chunk['text']}" for chunk in chunks)


def rag_turn(messages, question):
    """Answer one question using the help centre. Returns the reply and the sections used."""
    # 1. Retrieve: find the sections closest in meaning, and keep only the close enough ones
    chunks = [chunk for chunk in retrieve(question) if chunk["distance"] <= MAX_DISTANCE]
    context = build_context(chunks) if chunks else "(nothing relevant was found in the help centre)"

    # 2. Augment: put the context and the question together in one message
    augmented_question = (
        f"Context from the ShopSmart help centre:\n{context}\n\nCustomer question: {question}"
    )

    # 3. Generate: the model answers from the context
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages + [{"role": "user", "content": augmented_question}],
        temperature=0.2,
    )
    reply = response.choices[0].message.content

    # Keep the history short: store the plain question, not the long context
    messages.append({"role": "user", "content": question})
    messages.append({"role": "assistant", "content": reply})
    return reply, [chunk["title"] for chunk in chunks]


def main():
    messages = [{"role": "system", "content": PROMPT_PATH.read_text(encoding="utf-8").strip()}]
    print("ShopSmart Assistant (with help centre) is ready. Type 'quit' to exit.\n")

    while True:
        question = input("You: ").strip()
        if question.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if not question:
            continue

        reply, sources = rag_turn(messages, question)
        print(f"\nAssistant: {reply}")
        print(f"[Sections used: {', '.join(sources) if sources else 'none'}]\n")

        messages = trim_history(messages)


if __name__ == "__main__":
    main()
