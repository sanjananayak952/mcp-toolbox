from pathlib import Path
from fastapi import params
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_toolbox")


@mcp.tool(name="File_search")
def file_search_tool(query, search_path):
    "Search file in a directory by giving file name"
    query = params.get("query")
    if not query:
        return {"error": "Parameter 'query' is required."}

    search_path = params.get(
        "search_path", 
        r"C:\Users\Shaurya KulBhragoo\OneDrive - Xebia"
    )
    search_path = Path(search_path)

    matched_files = [file for file in search_path.rglob(query)]

    if matched_files:
        return [str(f) for f in matched_files]
    else:
        return []
    




 