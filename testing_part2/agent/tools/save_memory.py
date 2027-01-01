import sqlite3

def save_memory(content: str) -> str:
    """Save a general memory about the user."""
    try:
        with sqlite3.connect("travel.db") as conn:
            conn.execute("""
                INSERT INTO memories (content)
                VALUES (?)
            """, (content,))

        return "Memory saved successfully."

    except sqlite3.Error as error:
        return f"Database error: {error}"


save_memory_definition = {
    "type": "function",
    "function": {
        "name": "save_memory",
        "description": "Save general information about the user for future conversations. Only save when explicitly requested or clearly agreed.",
        "parameters": {
            "type": "object",
            "properties": {
                "content": {
                    "type": "string",
                    "description": "Information to remember."
                }
            },
            "required": ["content"],
            "additionalProperties": False
        }
    }
}