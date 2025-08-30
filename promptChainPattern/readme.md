# Prompt Chain Agentic Pattern   

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)  
![Dependencies](https://img.shields.io/badge/dependencies-openai%20%7C%20pydantic%20%7C%20python--dotenv-brightgreen)  
![Status](https://img.shields.io/badge/status-active-success)  

This project demonstrates a **prompt-chaining agentic design pattern** using the OpenAI API.  
It generates a document in three stages:

1. **Outline generation**  
2. **Outline validation** (strict gate check)  
3. **Final document generation**  

The pipeline ensures low-quality topics are rejected before full document creation.  

---

## 🔧 Setup Instructions  

### 1. Clone & create a virtual environment  
```bash
git clone <your-repo-url>
cd <your-project-folder>

python -m venv .venv
source .venv/bin/activate   # On Mac/Linux
.venv\Scripts\activate      # On Windows
```

### 2. Install dependencies  
```bash
pip install -r requirements.txt
```

### 3. Set your OpenAI API Key  
Create a `.env` file in the project root:  

```ini
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

> ⚠️ Do **not** commit `.env` to version control. Add it to `.gitignore`.  

### 4. Run the script  
```bash
python prompt_chaining.py "AI in Healthcare"
```

If the topic is too vague (e.g., `"stuff"`), the validation gate will stop the process.  

---

## 📁 Project Structure  

```
.
├── promptChainPattern/
│   ├── prompt_chaining.py   # Main code
│   └── readme.md            # Documentation for promptChainPattern
├── requirements.txt         # Python dependencies
├── .env                     # Your API key (not in git)
└── README.md                # Project documentation

```

---

## ✅ Example Output  

```text
Title: The Future of AI in Healthcare

--- Document Content ---
Introduction: ...
Section 1: AI in diagnostics ...
Section 2: Personalized treatment ...
...

Conclusion:
AI has the potential to revolutionize healthcare...
```

---

## 🚀 Notes  

- Logging is enabled and will print progress to the console.  
- The default validation confidence threshold is **0.8**.  
- Requires **Python 3.9+** (due to `pydantic>=2`).  
