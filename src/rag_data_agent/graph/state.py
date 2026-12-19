from typing import TypedDict, Optional, Any


class AgentState(TypedDict):
    question:str
    session_id:str

    next_agent: str
    selected_agent: list[str]

    sql_query: str
    sql_result: Any

    retrieved_documents: list[dict]

    analysis_result: str
    chart_data: Optional[dict]

    research_result: str

    validation_result: str
    is_valid: bool

    final_answer: str
    error: Optional[str]
