from datetime import date


def check_calendar(date: str) -> str:
    """Return calendar events for a given date."""

    # Placeholder data for learning purposes
    return "10am: Team standup, 2pm: Dentist appointment"


# Description provided to the LLM
definition = {
    "type": "function",
    "function": {
        "name": "check_calendar",
        "description": "Check the user's calendar for events on a given date.",
        "parameters": {
            "type": "object",
            "properties": {
                "date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format."
                }
            },
            "required": ["date"]
        }
    }
}