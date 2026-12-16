from langchain_groq import ChatGroq
from src.rag_data_agent.config.settings import groq_api_key
from src.rag_data_agent.graph.state import AgentState

# These functions should be implemented in your existing modules.
from src.rag_data_agent.databases.schema_inspector import (
    get_database_schema
)
from src.rag_data_agent.tools.sql_tools import (
    execute_readonly_query
)

llm_model = ChatGroq(model="qwen/qwen3.8-27b", temperature=0, groq_api_key=groq_api_key)

def sql_agent(state: AgentState) -> AgentState:
    question=state["question"]

    schema=get_database_schema()

    prompt=f"""
    You are an autonomous SQL agent that can query structured datasets stored in PostgreSQL.
    
    {schema}
    {question}
   
   Instructions:
    - Generate a valid PostgreSQL SELECT query.
    - Use only tables and columns present in the schema.
    - Do not generate INSERT, UPDATE, DELETE, DROP or DDL.
    - Do not invent table or column names.
    - Return only SQL, without Markdown code fences.
    
    """

    response = llm_model.invoke(prompt)
    sql_query = response.content.strip()

    result=execute_readonly_query(sql_query)

    return{
        "sql_query": sql_query,
        "next_agent": result
    }