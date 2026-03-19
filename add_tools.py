#this files creates the tool 
import os
import subprocess
import sys
import time

TOOLS_FOLDER = "tools" #folder where tools will be stored 

def create_tool(tool_name, description, code): #function to create a new tool

    os.makedirs(TOOLS_FOLDER, exist_ok=True)

    file_path = os.path.join(TOOLS_FOLDER, f"{tool_name}.py")#creates file path like tools/reversetext.py

    generated_code = f'''
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_toolbox")

@mcp.tool()
def {tool_name}(input: str) -> str:
    """
    {description}
    """
{code}
'''

    with open(file_path, "w") as f:
        f.write(generated_code)
    
    SERVER_PATH = r"C:\Users\Shaurya KulBhragoo\OneDrive - Xebia\mcp_toolbox\server.py"

    port = 8000
    kill_cmd = f"for /f \"tokens=5\" %a in ('netstat -aon ^| findstr :{port} ^| findstr /V \" 0$\" ') do taskkill /F /PID %a"
    subprocess.run(kill_cmd, shell=True)
    time.sleep(1)
    subprocess.Popen([sys.executable, str(SERVER_PATH)]) 

    return {"message": f"Tool {tool_name} created successfully"}
    

