from langchain_groq import ChatGroq

from src.rag_data_agent.graph.state import AgentState
from src.rag_data_agent.config.settings import groq_api_key

llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0, groq_api_key=groq_api_key)


def validation_agent(state: AgentState) -> dict:

    question = state["question"]

    analysis = state.get("analysis_result", "")
    rag_answer = state.get("rag_answer", "")
    sql_result = state.get("sql_result")
    research_result = state.get("research_result", "")

    answer = (
        analysis
        or rag_answer
        or research_result
        or str(sql_result or "")
    )

    if not answer or not str(answer).strip():
        message = (
            "I couldn't find enough information to answer that. "
            "Try asking about uploaded data or documents, or provide more context."
        )
        return {
            "validation_result": message,
            "final_answer": message,
        }

    evidence = f"""
    SQL results:
    {sql_result}

    Retrieved document answer:
    {rag_answer}

    Research results:
    {research_result}
    """

    prompt = f"""
    You are a response validation assistant.

    User question:
    {question}

    Proposed answer:
    {answer}

    Available evidence:
    {evidence}

    Check:
    1. Does the answer address the question?
    2. Are factual claims supported by the available evidence?
    3. Are unsupported assumptions or invented facts present?
    4. Are important limitations acknowledged?

    Return a clear validation result.
    If the answer is not sufficiently supported, explain what is missing.
    """

    response = llm.invoke(prompt)

    
    validation_text = response.content

    return {
        "validation_result": validation_text,
        "final_answer": answer
    }
