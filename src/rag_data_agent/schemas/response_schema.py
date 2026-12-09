
from pydantic import BaseModel, Field
from typing import Optional, List, Any, Literal


class SourceReference(BaseModel):

    source_id: str

    filename: str

    source_type: Literal["database", "document", "web"]

    page_number: Optional[int] = None

    content: Optional[str] = None


class ChartData(BaseModel):

    chart_type: Literal["bar", "line", "pie", "scatter"]

    title: str

    x_axis: Optional[str] = None

    y_axis: Optional[str] = None

    data: List[dict] = Field(default_factory=list)


class ValidationResult(BaseModel):

    is_valid: bool

    warnings: List[str] = Field(default_factory=list)

    message: Optional[str] = None


class QueryResponse(BaseModel):

    query_id: str

    session_id: Optional[str] = None

    question: str

    answer: str

    sql_query: Optional[str] = None

    sql_results: Optional[List[dict]] = None

    sources: List[SourceReference] = Field(default_factory=list)

    chart: Optional[ChartData] = None

    validation: Optional[ValidationResult] = None

    status: Literal["success", "failed", "partial"] = "success"

    error: Optional[str] = None
