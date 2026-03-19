# from langchain_openai import ChatOpenAI
# from langchain.agents import create_agent
# from langchain_core.tools import tool
# import requests
# from jinja2 import Environment, FileSystemLoader

# from dotenv import load_dotenv
# import os

# load_dotenv()

# api_key=os.getenv("OPENAI_API_KEY")

# llm = ChatOpenAI(model="gpt-4o-mini", api_key=api_key)

# @tool
# def query_tool(query: str) -> str:
#     """
#     Sends a query to the backend server (which has MCP tools)
#     and returns the response.
#     """
#     SERVER_URL = "http://127.0.0.1:8000"
#     # try:
#     #     response = requests.post(SERVER_URL, json={"query": query})
#     #     if response.status_code == 200:
#     #         return response.json().get("answer", "No answer received")
#     #     else:
#     #         return f"Server error: {response.status_code}"
#     # except Exception as e:
#     #     return f"Request failed: {e}"
    
#     tools = [query_tool]

#     agent = create_agent(model=llm,
#                         tools=tools, 
#                         system_prompt="You are an intelligent assisstant that answers user questions based on the input query by accessing the tools present in the server")

#     result = agent.invoke("query")

#     return result

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.tools import tool
import requests
from jinja2 import Environment, FileSystemLoader
from dotenv import load_dotenv
import os
from pathlib import Path

# env = Environment(loader=FileSystemLoader("../prompts"))
env = Environment(loader=FileSystemLoader(str(Path(__file__).parent / "prompts")))

load_dotenv()

api_key=os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", api_key=api_key)

# query=input("enter your query")

@tool
def query_tool(query: str) -> str:
    """
    Sends a query to the backend server (which has MCP tools)
    and returns the response.
    """
    SERVER_URL = "http://127.0.0.1:8000/mcp"

    try:
        response = requests.post(SERVER_URL, json={"query": query})
        return response.json().get("answer", "No answer")
    except Exception as e:
        return f"Error: {e}"

tools = [query_tool]
tool_info = [{"name": t.name, "description": t.description} for t in tools]

# Jinja system prompt
system_prompt = env.get_template("system_prompt.jinja2").render()

agent = create_agent(model=llm,
                    tools=tools, 
                    system_prompt=system_prompt)




