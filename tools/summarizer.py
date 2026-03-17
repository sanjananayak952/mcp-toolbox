import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

def register(mcp):
    @mcp.tool()
    def summarize_text(text: str):
        """Summarize the given text clearly and concisely."""
        prompt = f"""
    Summarize the following text.
    Reduce redundancy and compress the information clearly.

    Text:
    {text}
    """
        response = client.chat.completions.create(model="gpt-4o-mini", temperature=0, messages=[{"role": "user", "content": prompt}])
        return response.choices[0].message.content