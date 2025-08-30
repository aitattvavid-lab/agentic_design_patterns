# 🧭 Agentic Router Demo

This project demonstrates a simple **agentic pattern** using the OpenAI Chat Completions API with **function calling**.  
The assistant can either respond directly or call external tools, run them, and then use the results in its final response.  

Currently, two example tools are included:
- 🌡️ **Weather Tool** — fetches the current temperature at given coordinates using the [Open-Meteo API](https://open-meteo.com).  
- 📚 **Knowledge Base Tool** — retrieves information from a local `educative_kb.json`.

---

## 📂 Project Structure

```
agentic_router/
├── agentic_router/ # Main Python package
│ ├── init.py
│ ├── main.py # Entry point (run with: python -m agentic_router.main)
│ ├── config.py # Env vars, OpenAI client, logging config
│ ├── registry.py # Tool schemas (for OpenAI function-calling)
│ ├── dispatcher.py # Maps tool names → Python functions
│ ├── router.py # Core agentic router logic (LLM + tool orchestration)
│ └── tools/ # All external tools
│ ├── init.py
│ ├── weather.py # Weather API tool (fetch_temperature)
│ └── kb.py # Knowledge base tool (retrieve_from_kb)
│
├── data/ # Local resources and datasets
│ └── educative_kb.json # Demo knowledge base (sample data)
│
├── .env.example # Example environment variables
├── requirements.txt # Python dependencies
└── README.md # Project documentation

```
---

## ⚙️ Setup

1. **Clone the repo** and navigate inside:
   ```bash
   git clone <your-repo-url>
   cd agentic_router

2. Create a virtual environment (recommended):
   ```bash
    python3 -m venv .venv
    source .venv/bin/activate   # Linux / macOS
    .venv\Scripts\activate      # Windows PowerShell

3. Install dependencies:
   ```bash
   pip install -r requirements.txt

4. Configure your API key: Create .env file and add the OPENAI_API_KEY
   ```bash
    OPENAI_API_KEY=sk-...
   ```

---

## ▶️ Running the Demo

```bash
python -m agentic_router.main
```
---
## 🚀 Quickstart Example

```bash
from agentic_router.router import run_agentic_router

print(run_agentic_router("What's the temperature in Bengaluru?"))
print(run_agentic_router("What new AI course is Educative releasing?"))
```

## 📚 Adding Your Own Tools

1. Create a new file in `agentic_router/tools/` (e.g., `time.py`).  

2. Implement your function:  

```python
def get_time(city: str) -> str:
    # return current time for a city
    return "10:30 AM in " + city
```
3. Register it:

- Add its schema to registry.py
- Add its function mapping in dispatcher.py

Now the assistant will be able to select and run your new tool!





   