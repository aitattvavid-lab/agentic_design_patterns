from typing import Any, Dict
from .tools.weather import fetch_temperature
from .tools.kb import retrieve_from_kb

def execute_function_call(name: str, args: Dict[str, Any]) -> Any:
    if name == "fetch_temperature":
        return fetch_temperature(**args)
    if name == "retrieve_from_kb":
        return retrieve_from_kb(**args)
    return f"Error: function {name} not found"
