# 🧰 MCP Toolbox

A dynamic, extensible tool execution framework built on **Model Context Protocol (MCP)** that allows AI agents to discover, load, and invoke tools at runtime.

---

## 🚀 Overview

**MCP Toolbox** is a modular system that bridges **LLM agents** with **custom backend tools** using MCP.

It enables:

* Dynamic tool creation and registration
* Automatic tool discovery from a folder
* Seamless integration with LangChain agents
* Real-time tool execution via a client-server architecture

This project demonstrates how to build **agentic systems that can scale by simply adding new tools without modifying core logic**.

---

## 🧠 Key Features

### 🔌 Dynamic Tool Loading

* Automatically scans the `/tools` directory
* Registers functions as MCP tools at runtime
* No need to modify server code when adding new tools

### 🤖 AI Agent Integration

* Uses LangChain agents with OpenAI models
* Agent intelligently decides when to call tools
* Supports tool chaining and reasoning

### 🛠️ Tool Generation System

* `add_tools.py` dynamically creates new tools
* Automatically restarts server to register new tools
* Enables rapid prototyping of capabilities

### 🌐 Client-Server Architecture

* **Server** exposes tools via MCP (HTTP streaming)
* **Client** connects and executes tools through an AI agent

### ⚡ Real-Time Tool Invocation

* Tools are discovered and invoked at runtime
* Supports asynchronous execution

---

## 🏗️ Architecture

```
User Input → Client (Agent) → MCP Server → Tools
                      ↓
               LLM decides:
            "Use tool or respond?"
```

### Components:

* **Server (`server.py`)**

  * Loads tools dynamically
  * Registers them using FastMCP
  * Exposes them over HTTP

* **Client (`client.py`)**

  * Connects to MCP server
  * Fetches available tools
  * Runs LangChain agent with tool access

* **Agent (`agent.py`)**

  * Utility script to inspect available tools

* **Tool Generator (`add_tools.py`)**

  * Dynamically creates new tools
  * Restarts server automatically

* **Tools (`/tools`)**

  * Each file = one tool
  * Auto-loaded without manual registration

---

## 📂 Project Structure

```
mcp-toolbox/
│
├── tools/                # Custom tool implementations
├── prompts/              # Prompt templates (if used)
├── apis/                 # External API integrations
│
├── server.py             # MCP server (tool loader + registry)
├── client.py             # AI agent client
├── agent.py              # Tool inspection script
├── add_tools.py          # Dynamic tool creator
├── initialize_server.py  # Server config
│
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Installation

```bash
git clone https://github.com/sanjananayak952/mcp-toolbox.git
cd mcp-toolbox
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_key
```

---

## ▶️ Running the Project

### 1️⃣ Start the MCP Server

```bash
python server.py
```

---

### 2️⃣ Run the Client (Agent)

```python
import asyncio
from client import chatbot

response = asyncio.run(chatbot("Your query here"))
print(response)
```

---

### 3️⃣ List Available Tools

```bash
python agent.py
```

---

## 🛠️ Creating a New Tool

You can dynamically create tools:

```python
from add_tools import create_tool

create_tool(
    tool_name="reverse_text",
    description="Reverses a string",
    code="""
    return input[::-1]
    """
)
```

✔ Tool is saved
✔ Server restarts
✔ Tool becomes instantly available

---

## 🧪 Example Workflow

1. User asks: *"Reverse this text: hello"*
2. Agent detects relevant tool
3. Calls `reverse_text`
4. Returns result: **"olleh"**

---

## 🧩 Tech Stack

* Python 3.10
* FastMCP (Model Context Protocol)
* LangChain
* OpenAI API
* FastAPI / Uvicorn
* AsyncIO

---

## 💡 Use Cases

* AI tool orchestration systems
* Plugin-based architectures
* Autonomous agents with external capabilities
* Rapid prototyping of AI-powered tools

---

## 🔮 Future Improvements

* UI dashboard for tool management
* Tool metadata validation
* Authentication for MCP server
* Logging & monitoring
* Multi-agent collaboration

---

## 👩‍💻 Author

**Sanjana Nayak**
GitHub: https://github.com/sanjananayak952



