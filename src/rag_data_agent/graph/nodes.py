from src.rag_data_agent.graph.state import AgentState
from src.rag_data_agent.agents.sql_agent import sql_agent
from src.rag_data_agent.agents.rag_agent import rag_agent
from src.rag_data_agent.agents.analysis_agent import analysis_agent
from src.rag_data_agent.agents.research_agent import research_agent
from src.rag_data_agent.agents.validation_agent import validation_agent
from src.rag_data_agent.agents.supervisor import supervisor_agent

AGENT_PRIORITY = [
    "sql",
    "rag",
    "research",
    "analysis"
]

def supervisor_node(state: AgentState) -> AgentState:
    """
    The supervisor agent is responsible for routing the question to the appropriate agent based on the question's content.
    It also manages the state of the conversation and ensures that the final answer is generated correctly.
    """
    result=supervisor_agent(state)

    selected = result.get("selected_agents", [])

    selected_set = set(selected)
    agent_order = [
        agent
        for agent in AGENT_PRIORITY
        if agent in selected_set
    ]

    if not agent_order:
        return {
            "selected_agents": [],
            "agent_order": [],
            "completed_agents": [],
            "final_answer": result.get("direct_answer")
            or "How can I help with your data or documents?",
        }

    return {
        "selected_agents": agent_order,
        "agent_order": agent_order,
        "completed_agents": [],
        "next_agent": agent_order[0] if agent_order else "validation"
    }

def sql_node(state: AgentState) -> AgentState:
    """
    The SQL agent is responsible for querying structured datasets stored in PostgreSQL.
    It generates a valid SQL query based on the question and executes it to retrieve the results.
    """
    
    result = sql_agent(state)

    return {
        **result,
        "completed_agents": state.get("completed_agents", []) + ["sql"]
    }

def rag_node(state: AgentState) -> AgentState:
    """"
    Execute RAG Agent
    """
    result=rag_agent(state)

    return {
        **result,
        "completed_agents": state.get("completed_agents", []) + ["rag"]
    }

def research_node(state: AgentState) -> dict:
    """
    Execute Research Agent.
    """

    result = research_agent(state)

    return {
        **result,
        "completed_agents": state.get("completed_agents", []) + ["research"]
    }


def analysis_node(state: AgentState) -> dict:
    """
    Execute Analysis Agent.
    """

    result = analysis_agent(state)

    return {
        **result,
        "completed_agents": state.get("completed_agents", []) + ["analysis"]
    }


def validation_node(state: AgentState) -> dict:
    """
    Validate the generated answer.
    """

    result = validation_agent(state)

    return result


    