from langchain_groq import ChatGroq
from src.rag_data_agent.config.settings import groq_api_key
from src.rag_data_agent.graph.state import AgentState
from src.rag_data_agent.tools.web_search_tools import search_web

llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0, groq_api_key=groq_api_key)


def research_agent(state: AgentState) -> dict:

    question = state["question"]

   
    search_results = search_web(question)

   
    context = str(search_results)

    
    prompt = f"""
    You are an external research assistant.

    User question:
    {question}

    Search results:
    {context}

    Instructions:
    - Summarize relevant findings.
    - Use only information supported by search results.
    - Include source URLs when available.
    - Distinguish facts from estimates.
    - Mention if the available information is insufficient.
    """

    response = llm.invoke(prompt)

    return {
        "research_result": response.content
    }
