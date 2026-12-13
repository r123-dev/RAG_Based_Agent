from fastapi import APIRouter
from src.rag_data_agent.agents.supervisor import supervisor_agent



router=APIRouter(
    prefix="/api",
    tags=["chat"]
)


@router.get("/chat")
async def chat_route(question: str):
    """
    Route for handling chat requests.
    This route receives a question, processes it through the supervisor agent, and returns the final answer.
    """

    # Initialize the agent state
    state = supervisor_agent.initialize_state()

    # Process the question through the supervisor agent
    final_answer = supervisor_agent.process_question(state, question)

    return {"answer": final_answer}