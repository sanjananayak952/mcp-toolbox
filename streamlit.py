import streamlit as st
import requests

st.title("MCP Dashboard")

tab1, tab2= st.tabs(["MCP Tool Creator", "Chatbot"])

with tab1:
    st.title("MCP Tool Creator")
    st.write("Create a new MCP tool")
    tool_name = st.text_input("Tool Name")
    description = st.text_area("Tool Description")
    code = st.text_area(
        "Tool Logic (inside function only)",
        height=200
    )
    if st.button("Create Tool"):
        if tool_name == "" or code == "":
            st.error("Please fill all fields")
        else:
            data = {
                "tool_name": tool_name,
                "description": description,
                "code": code
            }
            response = requests.post(
                "http://127.0.0.1:8001/add-tool",
                json=data
            )
            if response.status_code == 200:
                st.success(" Tool created successfully!")
            else:
                st.error(" Failed to create tool")

with tab2:
    st.title("Chatbot")
    st.write("Ask your question")
    user_query = st.text_input("Ask your question")
    if st.button("Send", key="chatbot_send"):
        if user_query:
            try:
                response = requests.post(
                    "http://127.0.0.1:8002/ask",
                    json={"query": user_query}
                )
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer received")
                    st.write("Bot:", answer)
                else:
                    st.error(f"Server error: {response.status_code}")
            except Exception as e:
                st.error(f"Request failed: {e}")
