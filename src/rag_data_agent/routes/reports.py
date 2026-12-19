
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import Literal

from src.rag_data_agent.services.report_service import (
    generate_report
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


class ReportRequest(BaseModel):
    session_id: str
    dataset_ids: list[str] = Field(default_factory=list)
    report_format: Literal["pdf", "xlsx", "csv"] = "pdf"
    include_charts: bool = True
    include_sources: bool = True


@router.post("/generate")
def create_report(request: ReportRequest):

    try:
        report_path = generate_report(
            session_id=request.session_id,
            dataset_ids=request.dataset_ids,
            report_format=request.report_format,
            include_charts=request.include_charts,
            include_sources=request.include_sources
        )

        return {
            "message": "Report generated successfully",
            "report_path": str(report_path),
            "download_url": f"/reports/download/{report_path.name}"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Report generation failed: {str(e)}"
        )


@router.get("/download/{filename}")
def download_report(filename: str):

    from pathlib import Path

    report_dir = Path("generated_reports").resolve()
    report_path = (report_dir / filename).resolve()

    if report_path.parent != report_dir:
        raise HTTPException(
            status_code=400,
            detail="Invalid report filename"
        )

    if not report_path.exists() or not report_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    return FileResponse(
        path=report_path,
        filename=report_path.name
    )
