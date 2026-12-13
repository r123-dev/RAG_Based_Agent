from typing import TypedDict, Optional, Any


class AgentState(TypedDict):
    question:str
    session_id:str

    # Routing 
    next_agent: str
    selected_agent: list[str]

    # SQL Agent
    sql_query: str
    sql_result: Any

    # RAG Agent
    retrieved_documents: list[dict]

    # Analysis Agent
    analysis_result: str
    chart_data: Optional[dict]

    # Research Agent
    research_result: str

    # Validation Agent
    validation_result: str
    is_valid: bool

    # Final response
    final_answer: str
    error: Optional[str]
