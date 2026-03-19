#this file receives requests from ui
from fastapi import FastAPI #FastAPI framework to create APIs.
from pydantic import BaseModel #request validation
from add_tools import create_tool #after add tool prompt 
from client import chatbot
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI() #itializes API server.

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For development, allows all origins
    allow_credentials=True,
    allow_methods=["*"], # Allows POST, GET, etc.
    allow_headers=["*"], # Allows Content-Type, Authorization, etc.
)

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


class QueryRequest(BaseModel):
    query: str

@app.post("/ask")
async def ask(request: QueryRequest):
    answer = await chatbot(request.query)
    return {"answer": answer}


# @app.get("/restart_server")
# def restart_server():
#     kill_server()
#     print("server has been killed ")
#     return 
 