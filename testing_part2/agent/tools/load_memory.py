import sqlite3

def load_memory(query: str = "") -> str:
    """Load saved preferences and memories."""
    try:
        with sqlite3.connect("travel.db") as conn:

            if query:
                search = f"%{query}%"

                preferences = conn.execute("""
                    SELECT key, value FROM preferences
                    WHERE key LIKE ? OR value LIKE ?
                """, (search, search)).fetchall()

                memories = conn.execute("""
                    SELECT content FROM memories
                    WHERE content LIKE ?
                """, (search,)).fetchall()

            else:
                preferences = conn.execute("""
                    SELECT key, value FROM preferences
                """).fetchall()

                memories = conn.execute("""
                    SELECT content FROM memories
                """).fetchall()

        results = []

        for key, value in preferences:
            results.append(f"Preference - {key}: {value}")

        for (content,) in memories:
            results.append(f"Memory: {content}")

        if not results:
            return "No matching memories or preferences found."

        return "\n".join(results)

    except sqlite3.Error as error:
        return f"Database error: {error}"


load_memory_definition = {
    "type": "function",
    "function": {
        "name": "load_memory",
        "description": "Retrieve saved user preferences and memories. Optionally search for specific information.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Optional keyword or topic to search for. Leave empty to retrieve everything."
                }
            },
            "required": [],
            "additionalProperties": False
        }
    }
}