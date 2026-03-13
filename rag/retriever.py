"""
Retriever module for the RAG pipeline.

Queries ChromaDB to find relevant knowledge chunks for a given query.
Falls back to empty results gracefully if the vector store has not been populated.
"""

from pathlib import Path

from services.embedding_provider import get_embeddings
from utils.logging import get_logger

logger = get_logger(__name__)

CHROMA_PERSIST_DIR = Path(__file__).parent.parent / ".chroma"
COLLECTION_NAME = "cloud_architecture"


def retrieve(query: str, k: int = 5) -> str:
    """
    Retrieve the top-k most relevant knowledge chunks for a query.

    Args:
        query: The search query (e.g. architecture task description).
        k: Number of chunks to retrieve.

    Returns:
        A single string with the retrieved chunks joined by newlines.
        Returns an empty string if the vector store is unavailable.
    """
    try:
        from langchain_chroma import Chroma

        embeddings = get_embeddings()
        vectorstore = Chroma(
            collection_name=COLLECTION_NAME,
            embedding_function=embeddings,
            persist_directory=str(CHROMA_PERSIST_DIR),
        )

        results = vectorstore.similarity_search(query, k=k)
        if not results:
            logger.debug("No results found for query: %s", query[:80])
            return ""

        chunks = [doc.page_content for doc in results]
        return "\n\n---\n\n".join(chunks)

    except Exception as exc:
        logger.warning("RAG retrieval failed (%s). Continuing without context.", exc)
        return ""
