
from src.rag_data_agent.graph.state import AgentState


def route_after_supervisor(state: AgentState) -> str:
    """
    Decide which agent should execute first.
    """

    agent_order = state.get("agent_order", [])

    if not agent_order:
        return "validation"

    return agent_order[0]


def route_after_agent(state: AgentState) -> str:
    """
    Find the next agent that has not executed yet.
    """

    agent_order = state.get("agent_order", [])

    completed_agents = set(
        state.get("completed_agents", [])
    )

    for agent in agent_order:

        if agent not in completed_agents:
            return agent

    # All selected agents have completed.
    return "validation"
