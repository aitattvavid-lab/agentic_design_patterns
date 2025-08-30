# Tool registry: how the model sees callable Python functions

master_tool_registry = [
    {
        "type": "function",
        "function": {
            "name": "fetch_temperature",
            "description": "Get current temperature (°C) for coordinates.",
            "parameters": {
                "type": "object",
                "properties": {
                    "lat": {"type": "number", "description": "Latitude"},
                    "lon": {"type": "number", "description": "Longitude"},
                },
                "required": ["lat", "lon"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "retrieve_from_kb",
            "description": "Retrieve information from the Educative knowledge base.",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "User question"},
                },
                "required": ["question"],
                "additionalProperties": False,
            },
        },
    },
]