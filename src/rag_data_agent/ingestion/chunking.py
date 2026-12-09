from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_text_into_chunks(text: str,chunk_size: int=1000,chunk_overlap: int=200) -> list[str]:
    """
    Split text into chunks using RecursiveCharacterTextSplitter.
    """

    if not text or not text.strip():
        raise ValueError("Cannot split empty text.")

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative and smaller than chunk_size."
        )
    
    splitter_text=RecursiveCharacterTextSplitter(chunk_size=chunk_size,chunk_overlap=chunk_overlap,separators=["\n\n", "\n", ". ", " ", ""])
    
    chunks=splitter_text.split_text(text)

    return [
        chunk.strip()
        for chunk in chunks
        if chunk.strip()
    ]


