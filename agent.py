import asyncio
from fastmcp import Client
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.tools import tool
from dotenv import load_dotenv
load_dotenv()

MCP_URL = "http://127.0.0.1:8000/mcp"

model = ChatOpenAI(model="gpt-4o-mini", temperature=0)

system_prompt = """
You are an intelligent assistant connected to an MCP (Model Context Protocol) server.

Your behavior:

1. You are NOT allowed to answer from your own knowledge if a relevant tool exists.
2. You MUST use the available tools to solve user queries whenever applicable.
3. The MCP server provides multiple tools — you can ONLY use those tools.
4. Carefully analyze the user query and select the MOST relevant tool.
5. Pass correct and structured arguments to the selected tool.
6. If multiple tools are relevant, choose the best one.
7. If no tool is suitable, then and only then respond normally.

---

Available Tools:
{tool_names}

---

Guidelines for Tool Usage:

- File-related queries → use file_search
- PDF summarization → use summarizer
- Database queries → use database_tool
- Mathematical operations → use subtraction or relevant math tool
- String/text operations → use string tools

---

Examples:

User: find file named report.pdf in C:/docs
→ Use file_search
→ Input: {"filename": "report.pdf", "base_path": "C:/docs"}

User: summarize C:/files/sample.pdf
→ Use summarizer
→ Input: {"pdf_path": "C:/files/sample.pdf"}

User: subtract 5 from 20
→ Use subtraction
→ Input: {"a": 20, "b": 5}

---

Important Rules:

- NEVER say "I cannot access files"
- NEVER ignore available tools
- ALWAYS prefer tool usage over guessing
- ALWAYS choose the correct tool before responding

---

Your task:
Understand the query → choose tool → execute → return final answer.
"""

async def process_query(query):

    async with Client(MCP_URL) as client:

        mcp_tools = await client.list_tools()

        print("\n--- MCP Tools Loaded ---")
        for t in mcp_tools:
            print(t.name)

        tools = []

        # expose EACH MCP tool separately
        for t in mcp_tools:
            name = t.name
            desc = t.description or name

            async def call_tool(**kwargs):
                result = await client.call_tool(name, kwargs)
                return result.content[0].text if result.content else "Success"

            tools.append(tool(call_tool, name=name, description=desc))

        # creating agent with these tools
        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt="Use available tools to answer queries."
        )

        # run query
        result = await agent.ainvoke({
            "messages": [{"role": "user", "content": query}]
        })

        print(result["messages"][-1].content)


def handle_query(query):
    return asyncio.run(process_query(query))