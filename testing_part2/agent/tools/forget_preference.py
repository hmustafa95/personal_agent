import sqlite3

def forget_preference(key: str) -> str:
    """Delete a saved user preference."""
    try:
        with sqlite3.connect("travel.db") as conn:
            cursor = conn.execute("""
                DELETE FROM preferences
                WHERE key = ?
            """, (key,))

            if cursor.rowcount == 0:
                return f"Preference '{key}' not found."

        return f"Preference '{key}' deleted successfully."

    except sqlite3.Error as error:
        return f"Database error: {error}"


forget_preference_definition = {
    "type": "function",
    "function": {
        "name": "forget_preference",
        "description": "Delete a previously saved user preference by its exact key. Only do this when requested by the user.",
        "parameters": {
            "type": "object",
            "properties": {
                "key": {
                    "type": "string",
                    "description": "Exact key of the preference to delete."
                }
            },
            "required": ["key"],
            "additionalProperties": False
        }
    }
}