import os
import tempfile
import streamlit as st
from openai import OpenAI
from gtts import gTTS
from streamlit_mic_recorder import mic_recorder

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

st.title("🎓 Professor Copilot Voice Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are Professor Copilot."
        }
    ]

# Show history
for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Text input
question = st.chat_input(
    "Type your question..."
)

# Voice input
audio = mic_recorder(
    start_prompt="🎤 Start Recording",
    stop_prompt="⏹ Stop Recording",
    key="voice"
)

# Text Question Processing
if question:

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

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.rerun()

    except Exception as e:

        st.error(f"Error: {e}")