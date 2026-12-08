import os
import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

st.title("🤖 Agent Builder Chatbot")

question = st.text_input("Ask a question:")

if question:

    response = client.responses.create(
        model="gpt-5.5",
        input=question
    )

    st.write("### AI Response")
    st.write(response.output_text)