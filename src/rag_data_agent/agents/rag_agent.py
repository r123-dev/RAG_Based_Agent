
from langchain_groq import ChatGroq
from src.rag_data_agent.config.settings import groq_api_key
from src.rag_data_agent.graph.state import AgentState
from src.rag_data_agent.tools.retrieval_tools import (
    retrieve_documents
)


llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0, groq_api_key=groq_api_key)


def rag_agent(state: AgentState) -> dict:

    question = state["question"]

    documents = retrieve_documents(
        query=question,
        k=5
    )

    if not documents:
        return {
            "retrieved_documents": [],
            "error": "No relevant document chunks were found."
        }

   
    context = "\n\n".join(
        [
            f"Source: {doc.get('source', 'Unknown')}\n"
            f"Content: {doc.get('text', '')}"
            for doc in documents
        ]
    )

   
    prompt = f"""
    You are a document question-answering assistant.

    Use only the following retrieved document context.

    Document context:
    {context}

    User question:
    {question}

    Instructions:
    - Answer using the provided context.
    - Do not invent information.
    - If the context does not contain the answer, say so.
    - Mention relevant document sources.
    """

    response = llm.invoke(prompt)

    return {
        "retrieved_documents": documents,
        "rag_answer": response.content
    }
