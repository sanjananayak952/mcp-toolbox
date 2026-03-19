
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_toolbox")

@mcp.tool()
def calculator_subtract(input: str) -> str:
    """
    Subtract two numbers
    """
def execute(input_data):
    a = input_data.get("a", 0)
    b = input_data.get("b", 0)
    return {
        "result": a - b
    }
