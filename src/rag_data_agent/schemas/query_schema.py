
from pydantic import BaseModel, Field
from typing import Optional, List


class QueryRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=3,
        description="User's natural language question"
    )

    session_id: Optional[str] = Field(
        default=None,
        description="Conversation session ID"
    )

    dataset_ids: Optional[List[str]] = Field(
        default=None,
        description="IDs of datasets available for analysis"
    )

    document_ids: Optional[List[str]] = Field(
        default=None,
        description="IDs of documents available for RAG"
    )

    include_chart: bool = Field(
        default=False,
        description="Whether the user wants a chart"
    )

    include_reasoning: bool = Field(
        default=False,
        description="Whether to include a concise explanation of the analysis"
    )
