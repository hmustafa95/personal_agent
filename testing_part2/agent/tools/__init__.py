from agent.tools.calendar import check_calendar, definition as calendar_definition
from agent.tools.calculator import calculator, definition as calculator_definition
from agent.tools.current_time import current_time, definition as current_time_definition
from agent.tools.get_weather import get_weather, definition as get_weather_definition
from agent.tools.search_web import search_web, definition as search_web_definition
from agent.tools.search_database import search_database, search_database_definition
from agent.tools.create_destination import create_destination, create_destination_definition
from agent.tools.delete_destination import delete_destination, delete_destination_definition
from agent.tools.save_memory import save_memory, save_memory_definition
from agent.tools.load_memory import load_memory, load_memory_definition
from agent.tools.save_preference import save_preference, save_preference_definition
from agent.tools.forget_preference import forget_preference, forget_preference_definition


# All available tool implementations
TOOL_FUNCTIONS = {
    "check_calendar": check_calendar,
    "calculator": calculator,
    "current_time": current_time,
    "get_weather": get_weather,
    "search_web": search_web,
    "search_database": search_database,
    "create_destination": create_destination,
    "delete_destination": delete_destination,
    "save_memory": save_memory,
    "load_memory": load_memory,
    "save_preference": save_preference,
    "forget_preference": forget_preference,
}


# All tool descriptions sent to the LLM
TOOLS = [
    calendar_definition,
    calculator_definition,
    current_time_definition,
    get_weather_definition,
    search_web_definition,
    search_database_definition,
    create_destination_definition,
    delete_destination_definition,
    save_memory_definition,
    load_memory_definition,
    save_preference_definition,
    forget_preference_definition,
]
