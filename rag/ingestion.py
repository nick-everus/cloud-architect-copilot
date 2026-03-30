"""
Document ingestion pipeline for the RAG knowledge base.

Reads markdown and text files from the knowledge/ directory,
splits them into chunks, and stores embeddings in ChromaDB.
"""

import os
import sys
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader, TextLoader

# Ensure project root is on PYTHONPATH when running as a script.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.embedding_provider import get_embeddings
from utils.logging import get_logger

logger = get_logger(__name__)

KNOWLEDGE_DIR = Path(__file__).parent.parent / "knowledge"
CHROMA_PERSIST_DIR = Path(__file__).parent.parent / ".chroma"
COLLECTION_NAME = "cloud_architecture"


def ingest_knowledge_base() -> int:
    """
    Load all documents from the knowledge directory into ChromaDB.

    Returns the number of document chunks ingested.
    """
    import chromadb
    from langchain_chroma import Chroma

    if not KNOWLEDGE_DIR.exists():
        logger.warning("Knowledge directory not found: %s", KNOWLEDGE_DIR)
        return 0

    # Collect all .md and .txt files
    docs = []
    for ext in ("*.md", "*.txt"):
        loader = DirectoryLoader(
            str(KNOWLEDGE_DIR),
            glob=f"**/{ext}",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"},
            silent_errors=True,
        )
        docs.extend(loader.load())

    if not docs:
        logger.info("No documents found in knowledge directory.")
        return 0

    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = splitter.split_documents(docs)

    embeddings = get_embeddings()
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_PERSIST_DIR),
    )

    logger.info("Ingested %d chunks into ChromaDB.", len(chunks))
    return len(chunks)


if __name__ == "__main__":
    from utils.logging import configure

    configure()
    count = ingest_knowledge_base()
    print(f"Ingested {count} chunks.")
