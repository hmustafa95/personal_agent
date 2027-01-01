import requests
from tavily import TavilyClient
from agent.config import TAVILY_API_KEY

client = TavilyClient()


def search_web(query: str) -> str:
    """Search the web and return relevant results."""

    try:
        response = client.search(
            query=query,
            search_depth="basic",
            max_results=10
        )

        results = response.get("results", [])

        if not results:
            return "No search results found."

        return "\n\n".join(
            f"Title: {result['title']}\n"
            f"URL: {result['url']}\n"
            f"Content: {result['content']}"
            for result in results
        )

    except Exception as e:
        return f"Search error: {e}"


definition = {
    "type": "function",
    "function": {
        "name": "search_web",
        "description": "Search the internet for current information, news, facts and relevant web pages.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query."
                }
            },
            "required": ["query"],
            "additionalProperties": False
        }
    }
}
