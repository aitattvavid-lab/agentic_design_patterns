# agentic_router/tools/kb.py
import json
import logging
from importlib.resources import files  # Python 3.9+
from typing import Dict, Any

def retrieve_from_kb(question: str) -> Dict[str, Any]:
    """Retrieves information from the packaged Educative knowledge base (demo)."""
    logging.info(f"Calling Knowledge Base for question: '{question}'...")

    # Point to agentic_router/data/educative_kb.json inside the package
    kb_path = files("agentic_router").joinpath("data/educative_kb.json")
    with kb_path.open("r", encoding="utf-8") as f:
        kb = json.load(f)
    return kb
