import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

st.title("Local LLM App (Ollama)")

st.sidebar.header("Settings")

# models that fit in 16GB of ram
MODELS = {
    "llama3.2:3b (~3b) — Best all-rounder": "llama3.2:3b",
    "mistral:7b (~5GB) — Great for reasoning": "mistral:7b",
    "gemma2:2b (~2GB) - Good for chat": "gemma2:2b",
    "phi3:mini (~3GB) - Strong for its size": "phi3:mini",
    "gemma3:4b (~3GB) - A better gemma2": "gemma3:4b",
    "deepseek-r1:8b (~5GB) - The largest LLM in this mix" : "deepseek-r1:8b"
}

selected_label = st.sidebar.selectbox("Choose a model", list(MODELS.keys()))
model_name = MODELS[selected_label]

temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7, help="Higher = more creative. Lower = more focused.")

# show ram usage estimates
ram_estimates = {
    "llama3.2:3b": "~3GB",
    "mistral:7b": "~5GB",
    "gemma2:2b": "~2GB",
    "phi3:mini": "~3GB",
    "gemma3:4b": "~3GB",
    "deepseek-r1:8b": "~5GB"
}

#──── Main chat ─────────────────────────────────────────────────────────────────────

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_model" not in st.session_state:
    st.session_state.current_model = model_name

# clear chat if model changes
if st.session_state.current_model != model_name:
    st.session_state.messages = []
    st.session_state.current_model = model_name
    st.toast(f"Switched to {model_name}, chat cleared!", icon="🔄")

if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []

# display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# chat input
if prompt := st.chat_input("How may I help you?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner(f"Thinking with {model_name}..."):
            model = ChatOllama(
                model = model_name,
                temperature = temperature,
                num_ctx=4096,  # context window — keep at 4096 to save RAM
                num_thread=6,  # use 6 CPU threads, leaves headroom for OS
            )

            history = []
            for msg in st.session_state.messages:
                if msg["role"] == "user":
                    history.append(HumanMessage(content=msg["content"]))
                else:
                    history.append(AIMessage(content=msg["content"]))

            response = model.invoke(history)
            reply = response.content
            st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
