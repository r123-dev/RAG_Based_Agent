from typing import Literal
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from src.rag_data_agent.config.settings import groq_api_key


from src.rag_data_agent.graph.state import AgentState


class RoutingDecision(BaseModel):
    agents: list[
        Literal["sql", "rag", "analysis", "research"]
    ] = Field(
        description="Specialist agents required for the question"
    )

    reason: str = Field(
        description="Why these agents are needed"
    )

    direct_answer: str = Field(
        default="",
        description="Answer for general questions that needs no specialist; at most three sentences",
    )

llm_model=ChatGroq(model="qwen/qwen3.8-27b", temperature=0, groq_api_key=groq_api_key)

def supervisor_agent(state: AgentState) -> AgentState:
    question=state["question"]

    router_llm=llm_model.with_structured_output(RoutingDecision)

    prompt = f"""
    You are the supervisor of an autonomous data analysis system.

    Available agents:
    1. sql: Query structured datasets stored in PostgreSQL.
    2. rag: Retrieve information from uploaded documents in ChromaDB.
    3. analysis: Analyze data and generate insights from existing results.
    4. research: Search external sources for current information.

    User question:
    {question}

    Rules:
    - Use SQL for questions about uploaded structured data.
    - Use RAG for questions about uploaded documents.
    - Use analysis when calculations, trends, comparisons or insights are needed.
    - Use research only when external/current information is needed.
    - Answer stable general-knowledge questions directly without selecting an agent.
    - When no specialist is needed, leave agents empty and provide direct_answer in at most three complete sentences.
    - Select multiple agents when the question needs multiple sources.
    - Do not select analysis without a data or retrieval task that can provide its input.
    """

    decision = router_llm.invoke(prompt)

    return {
        "selected_agents": decision.agents,
        "next_agent": decision.agents[0] if decision.agents else "end",
        "direct_answer": decision.direct_answer,
    }