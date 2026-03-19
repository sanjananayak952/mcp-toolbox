import os
from dotenv import load_dotenv

load_dotenv()
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent


# Initialize client globally

TOOL_URL = os.getenv("TOOLS_BASE_URL")
async def list_tools():
    client = MultiServerMCPClient(
            {
                "MCP_server": {
                    "url": "http://127.0.0.1:8000/mcp",
                    "transport": "streamable-http",
                }
            }
        )
    tools = await client.get_tools()
    print(tools)
    return tools


if __name__ == "__main__":

    x = asyncio.run(list_tools())
    print(x)
 