#this file receives requests from ui
from fastapi import FastAPI #FastAPI framework to create APIs.
from pydantic import BaseModel #request validation
from add_tools import create_tool #after add tool prompt 
from client import agent
from test import kill_server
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


class QueryRequest(BaseModel):
    query: str

@app.post("/ask")
def ask(request: QueryRequest):
    answer = agent.invoke({"input": request.query})
    # return {"answer": answer}
    x = answer.get('content')
    print(x)
    return {"answer": answer["messages"][-1].content}


# @app.get("/restart_server")
# def restart_server():
#     kill_server()
#     print("server has been killed ")
#     return 
 