
import streamlit as st
import ollama

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

# Title
st.title("🤖 AI Chatbot")
st.write("Chat with Gemma using Ollama")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = ollama.chat(
                    model="gemma3:1b",
                    messages=st.session_state.messages
                )

                answer = response["message"]["content"]

                st.write(answer)

                # Save assistant response
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Error: {e}")