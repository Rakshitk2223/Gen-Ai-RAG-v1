#!/usr/bin/env python3
import streamlit as st
from src.rag_chain import RAGChain
from src.config import APP_TITLE, APP_SUBTITLE, INPUT_PLACEHOLDER

st.set_page_config(
    page_title=APP_TITLE, layout="centered", initial_sidebar_state="collapsed"
)

st.markdown(
    """
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .block-container {
        padding-top: 2rem;
        max-width: 800px;
    }
    
    .main-header {
        text-align: center;
        padding: 1rem 0 2rem 0;
        border-bottom: 1px solid #e0e0e0;
        margin-bottom: 2rem;
    }
    
    .main-header h1 {
        color: #1a1a1a;
        font-size: 1.8rem;
        margin: 0;
    }
    
    .main-header p {
        color: #666;
        margin: 0.5rem 0 0 0;
    }
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    f"""
<div class="main-header">
    <h1>{APP_TITLE}</h1>
    <p>{APP_SUBTITLE}</p>
</div>
""",
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "rag" not in st.session_state:
    with st.spinner("Initializing..."):
        try:
            st.session_state.rag = RAGChain()
        except FileNotFoundError as e:
            st.error(str(e))
            st.stop()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input(INPUT_PLACEHOLDER):
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner(""):
            result = st.session_state.rag.query(prompt)
            st.markdown(result["response"])

    st.session_state.messages.append(
        {"role": "assistant", "content": result["response"]}
    )
