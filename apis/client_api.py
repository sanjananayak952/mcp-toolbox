from fastapi import FastAPI
from pydantic import BaseModel
from client import query_tool 

app = FastAPI()

class QueryRequest(BaseModel):
    query: str

@app.post("/ask")
def ask(request: QueryRequest):
    answer = query_tool(request.query)
    return {"answer": answer}