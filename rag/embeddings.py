"""
Embedding utilities for the RAG pipeline.

Thin wrapper around the embedding provider to generate embeddings
for document chunks and queries.
"""

from services.embedding_provider import get_embeddings


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Generate embeddings for a list of text strings."""
    embedder = get_embeddings()
    return embedder.embed_documents(texts)


def embed_query(query: str) -> list[float]:
    """Generate an embedding for a single query string."""
    embedder = get_embeddings()
    return embedder.embed_query(query)
