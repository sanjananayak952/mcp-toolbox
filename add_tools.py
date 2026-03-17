#this files creates the tool 
import os
import subprocess

TOOLS_FOLDER = "tools" #folder where tools will be stored 

def create_tool(tool_name, description, code): #function to create a new tool

    os.makedirs(TOOLS_FOLDER, exist_ok=True)

    file_path = os.path.join(TOOLS_FOLDER, f"{tool_name}.py")#creates file path like tools/reversetext.py

    generated_code = f'''
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_toolbox")

def register(mcp):
@mcp.tool()
def {tool_name}(input: str) -> str:
    """
    {description}
    """
{code}
'''

    with open(file_path, "w") as f:
        f.write(generated_code)
    
    subprocess.run(["taskkill", "-f", "server.py"])
    subprocess.Popen(["python", "server.py"],cwd=os.getcwd())

    return {"message": f"Tool {tool_name} created successfully"}
    

