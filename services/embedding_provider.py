"""
Embedding provider factory.

Returns an embedding model for use by the RAG pipeline. Supports:
- Local Hugging Face sentence-transformer embeddings (default)
- OpenAI embeddings (optional, requires OPENAI_API_KEY)
- Stub embeddings for tests and offline fallbacks
"""

import os
from langchain_core.embeddings import Embeddings


def get_embeddings() -> Embeddings:
    """
    Return a configured embedding model.

    Defaults to a local sentence-transformer model so RAG ingestion works
    without any external API key.
    """
    openai_key = os.getenv("OPENAI_API_KEY", "")
    embedding_provider = os.getenv("EMBEDDING_PROVIDER", "").strip().lower()

    if embedding_provider == "stub":
        return _StubEmbeddings()

    if embedding_provider == "openai" or (not embedding_provider and openai_key):
        return _make_openai_embeddings()

    return _make_local_embeddings()


def _make_openai_embeddings() -> Embeddings:
    from langchain_openai import OpenAIEmbeddings

    return OpenAIEmbeddings(model="text-embedding-3-small")


def _make_local_embeddings() -> Embeddings:
    """
    Use a local HuggingFace sentence-transformer model.
    Falls back to a stub if sentence-transformers is not installed.
    """
    try:
        from langchain_huggingface import HuggingFaceEmbeddings

        return HuggingFaceEmbeddings(
            model_name=os.getenv(
                "LOCAL_EMBEDDING_MODEL",
                "sentence-transformers/all-MiniLM-L6-v2",
            ),
            encode_kwargs={"normalize_embeddings": True},
        )
    except ImportError:
        return _StubEmbeddings()


class _StubEmbeddings(Embeddings):
    """Placeholder embeddings when no embedding backend is available."""

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [[0.0] * 384 for _ in texts]

    def embed_query(self, text: str) -> list[float]:
        return [0.0] * 384
