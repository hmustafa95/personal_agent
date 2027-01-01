def calculator(a: float, operator: str, b: float) -> str:
    """Perform a mathematical calculation."""

    if operator == "+":
        return str(a + b)
    elif operator == "-":
        return str(a - b)
    elif operator == "*":
        return str(a * b)
    elif operator == "/":
        if b == 0:
            return "Error: Division by zero"
        return str(a / b)
    elif operator == "**":
        return str(a ** b)
    elif operator == "%":
        return str(a % b)
    else:
        return "Error: Unsupported operator"


# Description provided to the LLM
definition = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "Perform a mathematical calculation using two numbers and an operator.",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {
                    "type": "number",
                    "description": "First number."
                },
                "operator": {
                    "type": "string",
                    "enum": ["+", "-", "*", "/", "**", "%"],
                    "description": "Mathematical operator."
                },
                "b": {
                    "type": "number",
                    "description": "Second number."
                }
            },
            "required": ["a", "operator", "b"],
            "additionalProperties": False
        }
    }
}