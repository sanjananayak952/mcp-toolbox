
import os
import importlib
import inspect
from mcp.server.fastmcp import FastMCP
import importlib.util
mcp = FastMCP("mcp_toolbox")

TOOLS_FOLDER = "tools"
loaded_tools=[]

def load_tools():
    for file in os.listdir(TOOLS_FOLDER):
        if file.endswith(".py") and file != "__init__.py":
            file_path = os.path.join(TOOLS_FOLDER,file)
            # module_name = f"tools.{file[:-3]}"
            spec = importlib.util.spec_from_file_location(file[:-3], file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            tool_func = None

            # Step 1: Look for explicit `tool` function
            if hasattr(module, "tool") and inspect.isfunction(module.tool):
                tool_func = module.tool
            # loaded_tools.append()
            else:
                # Step 2: fallback → pick first valid function
                for name, obj in inspect.getmembers(module):
                    if inspect.isfunction(obj) and obj.__module__ == module.__name__:
                        tool_func = obj
                        break
            if tool_func:
                tool_name = file[:-3]  # clean naming

                # Step 3: dynamically register as MCP tool
                mcp.tool(name=tool_name)(tool_func)

                loaded_tools.append(tool_name)
            else:
                print(f"[WARNING] No valid function found in {file}")

        
            # module = importlib.import_module(tool_func)


                # Inject mcp into module so @mcp.tool works
                # setattr(module, "mcp", mcp)

                # Reload module so decorators execute with injected mcp
                # importlib.reload(module)

        

if __name__=="__main__":
    load_tools()

    mcp.run(transport="streamable-http")
 