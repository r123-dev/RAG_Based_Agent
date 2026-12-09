import chromadb
from pathlib import Path


def get_chroma_client():
    """
    Create a persistent ChromaDB client.
    """
    global _client

    if _client is None:
        persist_directory = Path("storage/chroma")
        persist_directory.mkdir(parents=True, exist_ok=True)

        _client = chromadb.PersistentClient(
            path=str(persist_directory)
        )

    return _client