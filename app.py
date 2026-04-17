import streamlit as st
from agent import creer_agent
import os
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="Agent LangChain", page_icon="robot")
st.title("Agent LangChain")

if "agent" not in st.session_state:
    st.session_state.agent = creer_agent()
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Outils Disponibles")
    if "agent" in st.session_state:
        for tool in st.session_state.agent.tools:
            st.markdown(f"**{tool.name}**")
            st.caption(tool.description)
            st.divider()
    if st.button("Réinitialiser la conversation"):
        st.session_state.messages = []
        st.session_state.agent = creer_agent()
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Posez votre question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"): st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("L'agent réfléchit..."):
            res = st.session_state.agent.invoke({"input": prompt})
            out = res["output"]
            st.markdown(out)
            st.session_state.messages.append({"role": "assistant", "content": out})
