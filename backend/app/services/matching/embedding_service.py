from functools import lru_cache

from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def get_embedding_model() -> SentenceTransformer:
    """
    Load the local sentence-transformer model.

    The model is cached so that it is loaded only once
    during the lifetime of the backend process.
    """

    return SentenceTransformer(
        MODEL_NAME
    )


def create_embeddings(
    texts: list[str],
):
    """
    Convert text values into normalized embedding vectors.
    """

    if not texts:
        return []

    model = get_embedding_model()

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
    )

    return embeddings