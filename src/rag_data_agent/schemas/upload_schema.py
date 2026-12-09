
from pydantic import BaseModel, Field
from typing import Optional, Literal
from datetime import datetime


class UploadResponse(BaseModel):
    file_id: str = Field(
        ...,
        description="Unique ID assigned to the uploaded file"
    )

    filename: str = Field(
        ...,
        description="Original uploaded filename"
    )

    file_type: Literal["csv", "xlsx", "xls", "pdf", "docx", "txt"]

    file_category: Literal["structured", "unstructured"]

    status: Literal["uploaded", "processing", "completed", "failed"]

    message: Optional[str] = None

    uploaded_at: datetime


class UploadStatusResponse(BaseModel):
    file_id: str

    filename: str

    status: Literal["uploaded", "processing", "completed", "failed"]

    message: Optional[str] = None
