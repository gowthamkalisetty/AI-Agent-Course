import os
import streamlit as st
from openai import OpenAI

# OpenAI Client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# Page Title
st.title("🎓 Professor Copilot")

# Initialize Memory
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """
You are Professor Copilot.

Teach like an experienced IIT professor.

For important concepts explain:

1. Definition
2. Why it exists
3. Problem it solves
4. Real-world examples
5. AI use cases
6. Common misconceptions
7. Corner cases

Ask one question at a time.

Encourage first-principles thinking.

Use Predict → Run → Explain.

Help students understand concepts deeply.
"""
        }
    ]

# Display Chat History
for message in st.session_state.messages:

    # Do not show system prompt
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat Input
question = st.chat_input("Ask Professor Copilot...")

# Process User Question
if question:

    # Show User Message
    with st.chat_message("user"):
        st.write(question)

    # Save User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # Call OpenAI
    response = client.responses.create(
        model="gpt-5.5",
        input=st.session_state.messages
    )

    answer = response.output_text

    # Show Assistant Response
    with st.chat_message("assistant"):
        st.write(answer)

    # Save Assistant Response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )