
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer
from src.rag_data_agent.databases.chroma import get_chroma_client

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

_model = None
_client = None


def get_embedding_model():
    """
    Load the embedding model once and reuse it.
    """
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model



def get_document_collection():
    """
    Get or create the document collection.
    """
    client = get_chroma_client()

    collection = client.get_or_create_collection(
        name="documents",
        metadata={"hnsw:space": "cosine"}
    )

    return collection


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Convert text chunks into embedding vectors.
    """
    if not texts:
        raise ValueError("No text provided for embedding.")

    model = get_embedding_model()

    vectors = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    return vectors.tolist()


def store_chunks(
    chunks: list[str],
    file_id: str,
    source: str
) -> int:
    """
    Generate embeddings and store chunks in ChromaDB.
    """

    if not chunks:
        raise ValueError("No chunks available to store.")

    collection = get_document_collection()

    embeddings = generate_embeddings(chunks)

    ids = [
        f"{file_id}_chunk_{index}"
        for index in range(len(chunks))
    ]

    metadatas = [
        {
            "file_id": file_id,
            "source": source,
            "chunk_index": index
        }
        for index in range(len(chunks))
    ]

    
    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(chunks)
