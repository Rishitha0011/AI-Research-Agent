# AI Research Agent 🤖 # Intelligent Research Assistant

An AI-powered research assistant built with LangGraph and a local LLM using Ollama.

An AI-powered research assistant built with **LangGraph**, **LangChain**, and **Ollama**.

The agent can understand user questions, decide when to use tools, perform calculations, and provide research-oriented responses using a locally running LLM.

## 🚀 Features

- 🤖 Local LLM using Ollama
- 🧠 LangGraph-based agent workflow
- 🔧 Tool calling with LangChain
- 🧮 Calculator tool for mathematical expressions
- 🔍 Web research capability using Tavily
- 🔐 Environment variable configuration
- ⚡ Runs locally without requiring a cloud LLM for the main agent

## 🛠️ Tech Stack

- Python
- LangGraph
- LangChain
- Ollama
- Llama 3.1 8B
- Tavily Search
- uv
- PowerShell / Windows

## 📁 Project Structure

```text
AI-Research-Agent/
│
├── src/
│   └── react_agent/
│       ├── context.py
│       ├── graph.py
│       ├── prompts.py
│       ├── state.py
│       ├── tools.py
│       └── utils.py
│
├── static/
├── tests/
├── .env.example
├── .gitignore
├── langgraph.json
├── pyproject.toml
├── README.md
└── uv.lock
