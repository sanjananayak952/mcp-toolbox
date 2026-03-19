# import os
# import importlib
# from mcp.server.fastmcp import FastMCP

# mcp = FastMCP("mcp_toolbox")

# TOOLS_FOLDER = "tools"

# def load_tools():
#     loaded_tools = []
#     for file in os.listdir(TOOLS_FOLDER):

#         if file.endswith(".py") and file != "__init__.py":
#             module_name = f"tools.{file[:-3]}"
#             module = importlib.import_module(module_name)
            
#             if hasattr(module, "register"):
#                 module.register(mcp)
#                 loaded_tools.append(module_name)
#                 print(f"Loaded tools: {module_name}")

# load_tools()
# # print("\nServer running\n")
# mcp.run(transport="streamable-http")

import os
import importlib
import sys
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_toolbox")

TOOLS_FOLDER = "tools"


def load_tools():
    for file in os.listdir(TOOLS_FOLDER):
        if file.endswith(".py") and file != "__init__.py":
            module_name = f"{TOOLS_FOLDER}.{file[:-3]}"

            try:
                # Import module
                module = importlib.import_module(module_name)

                # Inject mcp into module so @mcp.tool works
                setattr(module, "mcp", mcp)

                # Reload module so decorators execute with injected mcp
                importlib.reload(module)

                print(f"Loaded tools dynamically from: {module_name}")

            except Exception as e:
                print(f"Failed to load {module_name}: {e}")


load_tools()

mcp.run(transport="streamable-http")
 