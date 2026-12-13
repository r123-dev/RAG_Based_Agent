from src.rag_data_agent.ingestion.embeddings import  (get_document_collection, generate_embeddings)



def retrieve_documents( query: str,k: int = 5,file_ids: list[str] | None = None) -> list[dict]:
       """ Retrieve relevant document chunks from ChromaDB.

    Args:
        query: User's natural language question.
        k: Maximum number of chunks to retrieve.
        file_ids: Optional list of document IDs to search.

    Returns:
        List of dictionaries containing text and metadata."""

       if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

       if k <= 0:
        raise ValueError("k must be greater than zero.")

       collection=get_document_collection()

       if collection.count() == 0:
        return []

       # Generate embedding for the user's question.
       query_embedding = generate_embeddings([query])[0]

       where_filter = None

       if file_ids:
        if len(file_ids) == 1:
            where_filter = {
                "file_id": file_ids[0]
            }
        else:
            where_filter = {
                "file_id": {
                    "$in": file_ids
                }
            }

    # Retrieve similar chunks.
       results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(k, collection.count()),
        where=where_filter,
        include=["documents", "metadatas", "distances"]
    )

       retrieved_documents = []

       documents = results.get("documents", [[]])[0]
       metadatas = results.get("metadatas", [[]])[0]
       distances = results.get("distances", [[]])[0]
       ids = results.get("ids", [[]])[0]

       for index, document in enumerate(documents):

           metadata = metadatas[index] or {}

           retrieved_documents.append({
               "id": ids[index],
               "text": document,
               "source": metadata.get("source", "Unknown"),
               "file_id": metadata.get("file_id"),
               "chunk_index": metadata.get("chunk_index"),
               "distance": distances[index]
           })

       return retrieved_documents

       


