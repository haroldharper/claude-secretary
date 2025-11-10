"""
Streamlit UI for the Claude Secretarial Agent.

Simple chat interface for interacting with the AI secretary.
"""
import os

import streamlit as st
from dotenv import load_dotenv

from src.agent.agent import SecretarialAgent

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="AI Secretary",
    page_icon="🤖",
    layout="centered",
)

# Title
st.title("🤖 AI Secretary")
st.caption("Powered by Claude Sonnet 4.5")

# Initialize agent in session state
if "agent" not in st.session_state:
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        st.error("❌ ANTHROPIC_API_KEY not found in environment variables")
        st.info("Please create a .env file with your API key")
        st.stop()

    try:
        st.session_state.agent = SecretarialAgent(api_key=api_key)
        st.session_state.messages = []
    except Exception as e:
        st.error(f"❌ Error initializing agent: {e}")
        st.stop()

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if prompt := st.chat_input("What can I help you with?"):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = st.session_state.agent.run(prompt)
                st.write(response)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })
            except Exception as e:
                st.error(f"Error: {e}")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About")
    st.write(
        "This is an AI-powered secretary using Claude Sonnet 4.5. "
        "Ask me to help with scheduling, drafting emails, or answering questions!"
    )

    st.header("📊 Stats")
    st.metric("Messages", len(st.session_state.messages))

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.session_state.agent = SecretarialAgent(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )
        st.rerun()
