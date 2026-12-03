import re

from src.genai.embeddings import embed_texts
from src.genai.knowledge import load_chunks

QUESTIONS = [
    "How do I get my money back?",
    "My parcel was crushed when it arrived.",
    "How much does next-day delivery cost?",
    "Can I pay when the order arrives?",
    "I forgot my login.",
]

chunks = load_chunks()
chunk_texts = [f"{chunk['title']}. {chunk['text']}" for chunk in chunks]
chunk_vectors = embed_texts(chunk_texts)
question_vectors = embed_texts(QUESTIONS)

print(f"Chunks: {len(chunks)} | numbers in each embedding: {len(chunk_vectors[0])}")
print("First five numbers of one embedding:", [round(float(x), 3) for x in chunk_vectors[0][:5]])
print()


def words(text):
    """The set of words longer than 3 letters, in lower case."""
    return {word for word in re.findall(r"[a-z0-9']+", text.lower()) if len(word) > 3}


for question, question_vector in zip(QUESTIONS, question_vectors):
    print(f"QUESTION: {question}")

    # Search 1: keyword matching. Count the words the question and the chunk share.
    keyword_scores = [len(words(question) & words(text)) for text in chunk_texts]
    best_keyword = max(range(len(chunks)), key=lambda i: keyword_scores[i])
    if keyword_scores[best_keyword] == 0:
        print("  keyword search: found nothing (no shared words)")
    else:
        shared = keyword_scores[best_keyword]
        print(f"  keyword search: {chunks[best_keyword]['title']} ({shared} shared {'word' if shared == 1 else 'words'})")

    # Search 2: meaning. The dot product of two normalised embeddings is their similarity.
    similarities = chunk_vectors @ question_vector
    ranked = sorted(range(len(chunks)), key=lambda i: similarities[i], reverse=True)[:3]
    print("  meaning search:")
    for rank, i in enumerate(ranked, start=1):
        print(f"    {rank}. {chunks[i]['title']} (similarity {similarities[i]:.2f})")
    print()
