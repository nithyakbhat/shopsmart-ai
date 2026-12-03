from functools import lru_cache

from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def load_embedding_model():
    """Load the embedding model once. The first time, it is downloaded (about 90 MB)."""
    return SentenceTransformer(MODEL_NAME)


def embed_texts(texts):
    """Turn a list of texts into embeddings: one list of 384 numbers for each text.

    The embeddings are normalised, so comparing two of them with a dot product
    gives their cosine similarity (1 means the same meaning, 0 means unrelated).
    """
    model = load_embedding_model()
    return model.encode(texts, normalize_embeddings=True)
