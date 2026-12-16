
from langchain_groq import ChatGroq
from src.rag_data_agent.config.settings import groq_api_key
from src.rag_data_agent.graph.state import AgentState


llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0, groq_api_key=groq_api_key)


def analysis_agent(state: AgentState) -> dict:

    question = state["question"]

    sql_result = state.get("sql_result")
    rag_answer = state.get("rag_answer")
    research_result = state.get("research_result")

    prompt = f"""
    You are a professional business data analyst.

    User question:
    {question}

    SQL database results:
    {sql_result}

    Retrieved document answer:
    {rag_answer}

    External research:
    {research_result}

    Your tasks:
    1. Analyze the available information.
    2. Identify important patterns and trends.
    3. Perform calculations only when supported by the data.
    4. Compare information when appropriate.
    5. Explain findings in clear language.
    6. Do not invent missing values.
    7. Clearly mention limitations.

    Return a structured, readable analysis.
    """

    response = llm.invoke(prompt)

    return {
        "analysis_result": response.content
    }
