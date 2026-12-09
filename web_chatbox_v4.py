import os
import streamlit as st
from openai import OpenAI

# Create OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# Page Title
st.title("🤖 AI Learning Assistant")

# Persona Selection
mode = st.sidebar.selectbox(
    "Choose Mode",
    [
        "Professor Copilot",
        "VLSI Tutor"
    ]
)

# System Prompts
if mode == "Professor Copilot":
    system_prompt = """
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
Use first-principles thinking.
"""

else:
    system_prompt = """
You are a VLSI Professor.

For every VLSI topic explain:

1. Definition
2. Circuit Level Intuition
3. Real Hardware Example
4. Interview Questions
5. Common Mistakes

Keep explanations concise.
"""

# Clear Chat
if st.sidebar.button("Clear Chat"):

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    st.rerun()

# Initialize Memory
if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

# Update system prompt if mode changes
#st.session_state.messages[0] = {
#    "role": "system",
#    "content": system_prompt
#}
if "mode" not in st.session_state:
    st.session_state.mode = mode

if st.session_state.mode != mode:

    st.session_state.mode = mode

    st.session_state.messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    st.rerun()

# Show Chat History
for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat Input
question = st.chat_input(
    "Ask your question..."
)

if question:

    with st.chat_message("user"):
        st.write(question)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    try:

        response = client.responses.create(
            model="gpt-5.5",
            input=st.session_state.messages
        )

        answer = response.output_text

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

    except Exception as e:

        st.error(
            f"Error: {e}"
        )