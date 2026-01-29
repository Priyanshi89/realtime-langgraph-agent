# 🚀 Real-Time Analytics Agent using LangGraph 

This project implements a **Real-time Analytics AI Agent** using **LangGraph** that can intelligently decide how to answer user queries by:

- 🧠 Reasoning using a local LLM (Ollama)
- 🔍 Searching the web (DuckDuckGo)
- 🧮 Executing Python code for calculations and analytics

The agent dynamically chooses the correct tool (or combination of tools) based on the user’s query.

> ✅ Fully free  
> ✅ No paid APIs  
> ✅ Runs locally  
> ✅ Interview & resume ready  

---

## ✨ Features

- **Dynamic decision-making** using LangGraph
- **Local LLM inference** using Ollama (no API keys)
- **Web search capability** using DuckDuckGo
- **Python execution** for analytics and computations
- **State-based agent workflow** (not linear chains)
- **CLI-based interactive interface**

---

## 🧠 How the Agent Works (High-Level)

1. User enters a query
2. The LLM analyzes the intent
3. The agent decides to:
   - Answer directly (LLM only), or
   - Use Web Search, or
   - Execute Python code, or
   - Combine multiple tools
4. LangGraph orchestrates the flow using conditional routing
5. Final answer is returned to the user

---

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **LangGraph** – agent orchestration
- **LangChain** – core framework
- **Ollama** – local LLM runtime
- **DuckDuckGo Search (ddgs)** – free web search
- **PythonREPLTool** – code execution

---


---

## ⚙️ Setup Instructions

### 1️⃣ Create and activate virtual environment

```bash
python -m venv venv

```
### 2️⃣ Install dependencies
```bash
pip install -r requirements.txt

```

##  Use Cases

- **Real-time analytics assistant**
- **AI agent experimentation with LangGraph** 
- **Educational project for GenAI & agent systems**
- **Interview / portfolio demonstration**
- **Foundation for Streamlit or FastAPI apps**

## What This Project Demonstrates

• Understanding of agent-based architectures  
• Tool-aware LLM design and decision-making  
• State-based orchestration using LangGraph  
• Practical use of local LLMs via Ollama  
• Clean debugging, dependency management, and environment setup  






