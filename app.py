# Names: Pia Bhunia and Sujata Regmi
import streamlit as st
from tutor import get_tutor_response

# Creating the page
st.set_page_config(
    page_title="AI Python Tutor",
    page_icon="🐍",
    layout="wide"
)

st.title("🐍 AI-Powered Python Tutor")
st.write(
    "Learn Python through explanations, examples, "
    "debugging, and interactive exercises."
)

# Enabling conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "total_tokens" not in st.session_state:
    st.session_state.total_tokens = 0

# Sidebar/formatting
with st.sidebar:
    st.header("Tutoring Modules")

    mode = st.selectbox(
        "Choose a tutoring mode:",
        [
            "Automatic Detection",
            "Concept Explainer",
            "Code Example Generator",
            "Error Debugger",
            "Exercise Creator",
            "Feedback Provider"
        ]
    )

    st.divider()

    st.metric(
        "Total Session Tokens",
        st.session_state.total_tokens
    )

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.session_state.total_tokens = 0
        st.rerun()

# Display the previous messages in the chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask your Python tutor something...")

if user_input:

    # Save conversation history before the new message
    history = st.session_state.messages.copy()

    # Include the selected tutoring mode
    full_prompt = (
        f"Selected tutoring mode: {mode}\n"
        f"Student request: {user_input}"
    )

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Your tutor is thinking..."):
            try:
                answer, token_info = get_tutor_response(
                    full_prompt,
                    history
                )

                st.markdown(answer)

                # Save AI response
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

                # Update token counter
                st.session_state.total_tokens += (
                    token_info["total_tokens"]
                )

                st.caption(
                    f"Tokens used: {token_info['total_tokens']} "
                    f"| Input: {token_info['input_tokens']} "
                    f"| Output: {token_info['output_tokens']}"
                )

            except Exception as e:
                st.error(f"Error: {e}")