import os
import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

st.title("🤖 Agent Builder Chatbot")

# Create memory once
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful AI teacher."
        }
    ]

# Show chat history
for msg in st.session_state.messages:
    if msg["role"] != "system":
        st.write(f"**{msg['role'].title()}:** {msg['content']}")

# User input
question = st.text_input(
    "Ask a question:",
    key="user_input"
)

if st.button("Send") and question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    response = client.responses.create(
        model="gpt-5.5",
        input=st.session_state.messages
    )

    answer = response.output_text

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()