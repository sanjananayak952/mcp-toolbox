from dotenv import load_dotenv
load_dotenv()

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp-toolbox")
mcp.settings.host = "0.0.0.0"
mcp.settings.port = 8000
app = FastMCP()