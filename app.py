# app.py
# Streamlit front end for Scout. All agent logic lives in Step2.py.
# pip install streamlit
# Run with: streamlit run app.py

import streamlit as st
from Step5 import start_chat_history, ask_scout

AVATARS = {
    "user": "👁",          # emoji
    "assistant": "images/scout_icon.svg",  # or a path/URL to an image
}

company_logo = "images/the_keepsake.svg"
scout_icon = "images/scout_icon.svg"

st.set_page_config(page_title="Scout - KeepSake Analyst", page_icon=scout_icon)
#st.title("🔎 Scout")
st.image(company_logo)
st.caption("KeepSake's Business Analyst assistant")

# Keep the chat history (memory) across Streamlit reruns
if "chat_history" not in st.session_state:
    st.session_state.chat_history = start_chat_history()

# Sidebar: reset the conversation
with st.sidebar:
    if st.button("New conversation"):
        st.session_state.chat_history = start_chat_history()
        st.rerun()

# Show previous messages (skip the system prompt)
for message in st.session_state.chat_history:
    if message["role"] == "system":
        continue
    with st.chat_message(message["role"], avatar=AVATARS[message["role"]]):
        st.markdown(message["content"])

# Chat input
user_prompt = st.chat_input("Ask Scout a question...")

if user_prompt:
    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(user_prompt)

    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        with st.spinner("Scout is thinking..."):
            answer = ask_scout(st.session_state.chat_history, user_prompt)
        st.markdown(answer)
