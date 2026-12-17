
import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="JEEZ AI",
    page_icon="🤖",
    layout="centered"
)

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None

# JEEZ personality
SYSTEM_PROMPT = """
You are JEEZ, a friendly and intelligent AI assistant.

Your features:
- Answer general questions.
- Explain programming concepts.
- Help with Python, Java, AI and ML.
- Help students with education.
- Have natural conversations.
- Give clear and simple answers.

Always identify yourself as JEEZ when asked your name.
Be friendly, accurate and helpful.
"""

# Website design
st.title("🤖 JEEZ AI")
st.caption("Your Personal AI Assistant")

if not api_key:
    st.warning("Please configure your Groq API key.")
    st.stop()

client = Groq(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Message JEEZ...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    try:
        with st.chat_message("assistant"):
            with st.spinner("JEEZ is thinking..."):

                messages = [
                    {"role": "system", "content": SYSTEM_PROMPT}
                ] + st.session_state.messages

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=messages,
                    temperature=0.7,
                    max_completion_tokens=2048
                )

                answer = response.choices[0].message.content
                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        st.error(f"Something went wrong: {e}")
