
from fastapi import APIRouter, HTTPException, status

from src.rag_data_agent.schemas.query_schema import QueryRequest
from src.rag_data_agent.schemas.response_schema import QueryResponse

from src.rag_data_agent.graph.workflow import app


router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"]
)


@router.post(
    "/",
    response_model=QueryResponse,
    status_code=status.HTTP_200_OK
)
def chat_with_agent(request: QueryRequest):

    try:

        # Initial graph state
        initial_state = {
            "question": request.question,
            "session_id": request.session_id,

            "dataset_ids": request.dataset_ids or [],
            "document_ids": request.document_ids or [],

            "include_chart": request.include_chart,
            "include_reasoning": request.include_reasoning,

            "selected_agents": [],
            "agent_order": [],
            "completed_agents": [],

            "sql_query": "",
            "sql_result": None,

            "retrieved_documents": [],
            "rag_answer": "",

            "analysis_result": "",
            "research_result": "",

            "chart_data": None,
            "validation_result": "",
            "final_answer": ""
        }

        # Conversation configuration
        config = {
            "configurable": {
                "thread_id": request.session_id
            }
        }

        # Execute LangGraph
        result = app.invoke(
            initial_state,
            config=config
        )

        return QueryResponse(
            session_id=request.session_id,
            question=request.question,
            answer=result.get("final_answer", ""),
            sql_query=result.get("sql_query"),
            sql_result=result.get("sql_result"),
            retrieved_documents=result.get("retrieved_documents", []),
            analysis=result.get("analysis_result"),
            chart=result.get("chart_data"),
            validation=result.get("validation_result"),
            status="success"
        )

    except ValueError as exc:

        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc

    except Exception as exc:

        # Log exception server-side in production.
        raise HTTPException(
            status_code=500,
            detail="Unable to process the request."
        ) from exc
