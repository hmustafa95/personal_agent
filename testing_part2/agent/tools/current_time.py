from datetime import datetime

def current_time() -> str:
    """Retrieve the current time."""

    now = datetime.now()
    return now


# Description provided to the LLM
definition = {
    "type": "function",
    "function": {
        "name": "current_time",
        "description": "Retrieve the current time - HH-MM-SS.MS.",
        "parameters": {
            "type": "object",
            "properties": {
            },
            "required": [],
            "additionalProperties": False
        }
    }
}