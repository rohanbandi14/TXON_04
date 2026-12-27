
import streamlit as st

from assistant import get_response


# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="TXON AI Assistant",
    page_icon="🤖",
    layout="centered"
)


# ---------------------------------
# Custom Styling
# ---------------------------------

st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 35px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #888888;
        margin-bottom: 25px;
    }

    .utility-card {
        padding: 15px;
        border: 1px solid rgba(128,128,128,0.3);
        border-radius: 12px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------------
# Session State / Chat Memory
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------
# Sidebar
# ---------------------------------

with st.sidebar:
    st.title("🤖 TXON Assistant")

    st.write("Your personal AI assistant with basic utilities.")

    st.divider()

    st.subheader("Available Utilities")

    st.markdown("""
    🧮 **Calculator**

    Perform basic mathematical calculations.

    🌤️ **Weather Lookup**

    Check simulated weather for supported cities.

    💬 **AI Chat**

    Ask general questions using Groq AI.
    """)

    st.divider()

    st.caption("Powered by Python, Streamlit and Groq.")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ---------------------------------
# Main Interface
# ---------------------------------

st.markdown(
    '<div class="main-title">🤖 AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Chat, calculate and explore with your AI assistant.'
    '</div>',
    unsafe_allow_html=True
)


# ---------------------------------
# Utility Cards
# ---------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        '<div class="utility-card">🧮<br><b>Calculator</b></div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        '<div class="utility-card">🌤️<br><b>Weather</b></div>',
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        '<div class="utility-card">💬<br><b>AI Chat</b></div>',
        unsafe_allow_html=True
    )


st.divider()


# ---------------------------------
# Display Previous Messages
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":
            source = message.get("source")

            if source:
                st.caption(f"⚙️ Handled by: {source}")


# ---------------------------------
# User Input and Response
# ---------------------------------

prompt = st.chat_input("Ask me anything...")

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response, source = get_response(
                prompt,
                st.session_state.messages
            )

        st.markdown(response)

        if source:
            st.caption(f"⚙️ Handled by: {source}")

    # Save conversation history
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "source": source
    })
