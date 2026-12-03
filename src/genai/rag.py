from pathlib import Path

import chromadb

from src.genai.embeddings import embed_texts
from src.genai.knowledge import load_chunks

DB_PATH = Path(__file__).resolve().parent.parent.parent / "chroma_db"
COLLECTION_NAME = "shopsmart_help"

# Chunks further away than this are treated as "not relevant". It is only a first guess.
# You will test it and choose your own value in the lab.
MAX_DISTANCE = 0.75


def build_index():
    """Read the help centre, embed every chunk and store them in a Chroma collection."""
    chunks = load_chunks()
    client = chromadb.PersistentClient(path=str(DB_PATH))

    try:
        client.delete_collection(COLLECTION_NAME)  # start fresh, so edits to the file are picked up
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},  # measure distance as 1 minus cosine similarity
        embedding_function=None,            # we make the embeddings ourselves
    )
    texts_to_embed = [f"{chunk['title']}. {chunk['text']}" for chunk in chunks]
    collection.add(
        ids=[chunk["id"] for chunk in chunks],
        documents=[chunk["text"] for chunk in chunks],
        metadatas=[{"title": chunk["title"]} for chunk in chunks],
        embeddings=[vector.tolist() for vector in embed_texts(texts_to_embed)],
    )
    return len(chunks)


def retrieve(question, k=3):
    """Find the k chunks closest in meaning to the question.

    Returns a list of dictionaries (closest first) with the title, the text and
    the distance. A smaller distance means a closer match.
    """
    client = chromadb.PersistentClient(path=str(DB_PATH))
    collection = client.get_collection(COLLECTION_NAME, embedding_function=None)

    question_vector = embed_texts([question])[0].tolist()
    result = collection.query(query_embeddings=[question_vector], n_results=k)

    return [
        {"title": metadata["title"], "text": document, "distance": round(float(distance), 3)}
        for document, metadata, distance in zip(
            result["documents"][0], result["metadatas"][0], result["distances"][0]
        )
    ]


if __name__ == "__main__":
    count = build_index()
    print(f"Stored {count} chunks in {DB_PATH}")
