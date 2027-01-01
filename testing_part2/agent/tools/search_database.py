from rag.retriever import Retriever

_retriever = None


def search_database(
    query: str,
    n_results: int = 5
) -> str:
    """Search travel documents for relevant information."""

    global _retriever

    try:
        if _retriever is None:
            _retriever = Retriever()

        results = _retriever.retrieve(
            query=query,
            n_results=n_results
        )

        return _retriever.build_context(results)

    except Exception as error:
        print(f"Knowledge base search error: {error}")
        return "Knowledge base search failed."




search_database_definition = {
    "type": "function",
    "function": {
        "name": "search_knowledge_base",
        "description": (
            "Search the travel agency's internal knowledge base. "
            "Use this for information about destinations, hotels, "
            "travel policies, FAQs and other stored travel documents."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The information to search for."
                },
                "n_results": {
                    "type": "integer",
                    "description": "Number of relevant passages to retrieve.",
                    "default": 5
                }
            },
            "required": ["query"],
            "additionalProperties": False
        }
    }
}

