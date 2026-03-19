import os
from dotenv import load_dotenv

load_dotenv()
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent


# Initialize client globally

TOOL_URL = os.getenv("TOOLS_BASE_URL")


async def chatbot(message):

    client = MultiServerMCPClient(
        {
            "MCP_server": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable-http",
            }
        }
    )
    tools = await client.get_tools()
    print([t.name for t in tools])
    # print(tools)
    agent = create_agent("openai:gpt-4o-mini", tools)

    result = await agent.ainvoke({"messages": message})

    # Inspect each message in the chain
    for msg in result["messages"]:
        msg_type = msg.__class__.__name__

        if msg_type == "HumanMessage":
            print(f"[USER]: {msg.content}")

        elif msg_type == "AIMessage":
            if msg.tool_calls:
                # Agent decided to call a tool
                for tc in msg.tool_calls:
                    print(f"[TOOL CALL]: {tc['name']} → args: {tc['args']}")
                    print(f"[AI RESPONSE]: {msg.content}")
            else:
                print(f"[AI FINAL]: {msg.content}")

        elif msg_type == "ToolMessage":
            # This is the result returned from your MCP tool
            print(f"[TOOL RESULT] ({msg.name}): {msg.content[:200]}...")

    ai_messages = [m for m in result["messages"] if m.__class__.__name__ == "AIMessage"]
    return ai_messages[-1].content


if __name__ == "__main__":
    message = "get me all the workout types from the database"
    x = asyncio.run(chatbot(message=message))
    print(x)
 