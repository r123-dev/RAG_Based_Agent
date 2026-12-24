from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import MemorySaver
from src.rag_data_agent.graph.state import AgentState
from src.rag_data_agent.graph.nodes import (supervisor_node, sql_node, rag_node, analysis_node, research_node, validation_node)

from src.rag_data_agent.graph.edges import route_after_supervisor, route_after_agent


graph=StateGraph(AgentState)

graph.add_node("supervisor_node",supervisor_node)
graph.add_node("sql_node",sql_node)
graph.add_node("rag_node",rag_node)
graph.add_node("analysis_node",analysis_node)
graph.add_node("research_node",research_node)
graph.add_node("validation_node",validation_node)


graph.add_edge(START,"supervisor_node")

graph.add_conditional_edges("supervisor_node",route_after_supervisor,{
    "sql": "sql_node",
    "rag": "rag_node",
    "research": "research_node",
    "analysis": "analysis_node",
    "validation": "validation_node",
    "end": END,
})


for agent in ["sql","rag","research","analysis"]:
    graph.add_conditional_edges(f"{agent}_node",route_after_agent,{
        "sql": "sql_node",
        "rag": "rag_node",
        "research": "research_node",
        "analysis": "analysis_node",
        "validation": "validation_node"
    })


graph.add_edge("validation_node",END)


memory = MemorySaver()

app = graph.compile(
    checkpointer=memory
)