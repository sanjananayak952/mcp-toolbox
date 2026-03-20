import os
from dotenv import load_dotenv
from openai import OpenAI
from mcp.server.fastmcp import FastMCP
from jinja2 import Environment, FileSystemLoader
from pathlib import Path

env = Environment(loader=FileSystemLoader(str(r"C:\Users\Shaurya KulBhragoo\OneDrive - Xebia\mcp_toolbox\prompts")))

load_dotenv()

mcp = FastMCP("mcp_toolbox")

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

@mcp.tool(name="summarizer")
def summarize_text(text: str):
    """Summarize the given text clearly and concisely."""
    # prompt = load_prompt("summarizer_prompt.jinja2", text=text)
    prompt = env.get_template("summarizer_prompt.jinja2").render()
    # if len(prompt) > 12000:
    #     prompt = prompt[:12000]
    response = client.chat.completions.create(model="gpt-4o-mini", temperature=0, messages=[{"role": "user", "content": prompt}])
    return response.choices[0].message.content
