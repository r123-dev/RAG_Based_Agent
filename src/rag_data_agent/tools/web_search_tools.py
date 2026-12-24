
import os

from tavily import TavilyClient
from src.rag_data_agent.config.settings import tavily_api

def get_tavily_client():
    """
    Create Tavily client.
    """

    api_key = tavily_api

    if not api_key:
        raise ValueError("TAVILY_API_KEY is missing.")

    return TavilyClient(api_key=api_key)


def search_web(
    query: str,
    max_results: int = 5,
    search_depth: str = "advanced"
) -> list[dict]:
    """
    Search the web using Tavily.

    Returns:
        Search results with title, URL and content.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if not 1 <= max_results <= 10:
        raise ValueError("max_results must be between 1 and 10.")

    if search_depth not in {"basic", "advanced"}:
        raise ValueError("Invalid search depth.")

    client = get_tavily_client()

    response = client.search(
        query=query,
        max_results=max_results,
        search_depth=search_depth,
        include_answer=False
    )

    results = []

    for item in response.get("results", []):
        results.append({
            "title": item.get("title"),
            "url": item.get("url"),
            "content": item.get("content"),
            "score": item.get("score")
        })

    return results
