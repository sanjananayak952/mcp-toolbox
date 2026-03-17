import os
import importlib
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_toolbox")

TOOLS_FOLDER = "tools"

def load_tools():
    loaded_tools = []
    for file in os.listdir(TOOLS_FOLDER):

        if file.endswith(".py") and file != "__init__.py":
            module_name = f"tools.{file[:-3]}"
            module = importlib.import_module(module_name)
            
            if hasattr(module, "register"):
                module.register(mcp)
                loaded_tools.append(module_name)
                print(f"Loaded tools: {module_name}")

load_tools()
# print("\nServer running\n")
mcp.run(transport="streamable-http")
