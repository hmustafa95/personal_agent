import sqlite3

def delete_destination(name: str) -> str:
    """Delete a destination from the travel agency database."""
    try:
        with sqlite3.connect("travel.db") as conn:
            cursor = conn.execute(
                "DELETE FROM destinations WHERE name = ?",
                (name,)
            )

            if cursor.rowcount == 0:
                return f"Destination {name} not found."

        return f"Destination {name} deleted successfully."

    except sqlite3.IntegrityError:
        return f"Cannot delete {name}: it is still used by travel packages."
    except sqlite3.Error as e:
        return f"Database error: {e}"


delete_destination_definition = {
    "type": "function",
    "function": {
        "name": "delete_destination",
        "description": "Delete a destination from the travel agency database by its name.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Name of the destination to delete."
                }
            },
            "required": ["name"],
            "additionalProperties": False
        }
    }
}