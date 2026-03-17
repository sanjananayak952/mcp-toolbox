#this file receives requests from ui
from fastapi import FastAPI #FastAPI framework to create APIs.
from pydantic import BaseModel #request validation
from add_tools import create_tool #after add tool prompt 

app = FastAPI() #itializes API server.


class ToolRequest(BaseModel):
    tool_name: str
    description: str
    code: str


@app.post("/add-tool")
def add_tool(tool: ToolRequest):

    result = create_tool(
        tool.tool_name,
        tool.description,
        tool.code
    )

    return result
