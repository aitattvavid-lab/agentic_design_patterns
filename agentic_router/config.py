import os
import logging
from dotenv import load_dotenv
from openai import OpenAI

# Logging: keep it simple but useful
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

# Load env (.env in project root)
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Export it or put it in a .env file.\n"
        'Example:\n  export OPENAI_API_KEY="sk-..."'
    )

client = OpenAI(api_key=OPENAI_API_KEY)

# Centralize the model name
MODEL = "gpt-4.1"