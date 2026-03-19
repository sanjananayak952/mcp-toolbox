import os
import psycopg2
from openai import OpenAI
from jinja2 import Environment, FileSystemLoader
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from pathlib import Path
from initialize_server import mcp
load_dotenv()


# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

env = Environment(loader=FileSystemLoader(str(r"C:\Users\Shaurya KulBhragoo\OneDrive - Xebia\mcp_toolbox\prompts")))


    


def get_connection():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT"),
        sslmode="require"
    )
    return conn


def generate_sql(question: str):

    template = env.get_template("database_prompt.jinja2")

    prompt = template.render(
        table_name="users",
        question=question
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You generate PostgreSQL SELECT queries."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    sql_query = response.choices[0].message.content.strip()

    # Remove formatting if LLM adds it
    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()

    return sql_query

@mcp.tool(name = "database-tool")
def tool(question: str):
    """Query the database using natural language"""

    try:
        sql_query = generate_sql(question)

        print("\nGenerated SQL:")
        print(sql_query)

        # Only SELECT queries allowed
        if not sql_query.lower().startswith("select"):
            return "Only SELECT queries are allowed."

        conn = get_connection()
        print("connection successful")

        cursor = conn.cursor()
        cursor.execute(sql_query)

        rows = cursor.fetchall()

        cursor.close()
        conn.close()

        return rows

    except Exception as e:
        return f"Database query failed: {e}"


# testing of tool
if __name__ == "__main__":

    print("\n=== Database Query Tool ===\n")

    question = input("Ask a question about the database:\n")

    result = tool(question)

    print("\nResult:\n")
    print(result)
 