import sqlite3

def save_preference(key: str, value: str) -> str:
    """Save or update a user preference."""
    try:
        with sqlite3.connect("travel.db") as conn:
            conn.execute("""
                INSERT INTO preferences (key, value)
                VALUES (?, ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value
            """, (key, value))

        return f"Preference '{key}' saved successfully."

    except sqlite3.Error as error:
        return f"Database error: {error}"


save_preference_definition = {
    "type": "function",
    "function": {
        "name": "save_preference",
        "description": "Save or update a user preference. Only save when the user explicitly asks or clearly agrees.",
        "parameters": {
            "type": "object",
            "properties": {
                "key": {
                    "type": "string",
                    "description": "Preference category, e.g. preferred_language."
                },
                "value": {
                    "type": "string",
                    "description": "The preference value."
                }
            },
            "required": ["key", "value"],
            "additionalProperties": False
        }
    }
}