
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_toolbox")

@mcp.tool()
def calculator_divide(input: str) -> str:
    """
    Divide two numbers
    """
def execute(input_data):
    a = input_data.get("a", 0)
    b = input_data.get("b", 1)

    if b == 0:
        return {
            "error": "Division by zero is not allowed"
        }

    return {
        "result": a / b
    }
