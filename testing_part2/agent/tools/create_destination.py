import sqlite3

def create_destination(name: str, country: str, description: str) -> str:
    """Add a new destination to the travel agency database."""

    try:
        with sqlite3.connect("travel.db") as conn:
            conn.execute("""
                INSERT INTO destinations (name, country, description)
                VALUES (?, ?, ?)
            """, (name, country, description))

        return f"Destination {name}, {country} created successfully."

    except sqlite3.IntegrityError:
        return f"Destination {name} already exists."

    except sqlite3.Error as e:
        return f"Database error: {e}"


create_destination_definition = {
    "type": "function",
    "function": {
        "name": "create_destination",
        "description": "Create a new travel destination in the database.",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "Destination name, e.g. Barcelona."
                },
                "country": {
                    "type": "string",
                    "description": "Country where the destination is located."
                },
                "description": {
                    "type": "string",
                    "description": "Short description of the destination."
                }
            },
            "required": ["name", "country", "description"],
            "additionalProperties": False
        }
    }
}