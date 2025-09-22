# 🚀 ak-coder

**ak-coder** is an **AI-powered autonomous coding agent** that takes a natural language project description (e.g., *"Build a colourful modern todo app in HTML, CSS, and JS"*) and generates a structured plan, architectural design, and actual implementation code.  

It leverages [LangChain](https://www.langchain.com/), [LangGraph](https://langchain-ai.github.io/langgraph/), and [Ollama](https://ollama.ai/) to orchestrate multi-step reasoning and coding with built-in file manipulation tools.

---

## ✨ Features

- 📝 **Planner Agent** – Converts user prompts into a structured project plan.  
- 🏗️ **Architect Agent** – Breaks the plan into explicit engineering tasks with ordered dependencies.  
- 💻 **Coder Agent** – Implements tasks step by step, writing and modifying files autonomously.  
- 📂 **Project Sandbox** – All files are created inside a `generated_project` directory for safety.  
- 🛠️ **Built-in Tools** – Supports reading, writing, listing files, and running shell commands.  
- 🔄 **Recursive Agent Graph** – Automatically continues coding until the project is complete.  

---

## 📦 Installation

### Requirements
- Python **3.13+**
- [Ollama](https://ollama.ai/) installed locally with the `gemma3:270m` model pulled.  

### Setup

```bash
# Clone the repository
git clone https://github.com/your-username/ak-coder.git
cd ak-coder

# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # on Linux/Mac
.venv\Scripts\activate      # on Windows

# Install dependencies
pip install -e .
