import logging

import streamlit as st

import config
from llm import generate_answer
from rag import search

st.set_page_config(page_title=f"{config.SHOP_NAME} Support", page_icon="🛍️")
st.title(f"🛍️ {config.SHOP_NAME} Support")
st.caption("Ask about delivery, returns, payments, orders or warranty.")

if "messages" not in st.session_state:
    st.session_state.messages = []


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            st.caption("📄 Source: " + ", ".join(message["sources"]))


def answer_question(question):
    try:
        chunks = search(question)
        if not chunks:
            return config.NOT_FOUND_MESSAGE, []
        return generate_answer(question, chunks)
    except Exception:
        logging.exception("Could not answer the question")  # visible in the app logs only
        return "Sorry, something went wrong. Please try again in a minute.", []


for message in st.session_state.messages:
    show(message)

asked = sum(m["role"] == "user" for m in st.session_state.messages)
limit_reached = asked >= config.MAX_QUESTIONS_PER_SESSION
if limit_reached:
    st.info("You have reached the question limit for this chat.")

question = st.chat_input(
    "Type your question...",
    max_chars=config.MAX_QUESTION_CHARS,
    disabled=limit_reached,
)

if question and question.strip():
    user_message = {"role": "user", "content": question.strip()}
    st.session_state.messages.append(user_message)
    show(user_message)

    with st.spinner("Checking the shop's documents..."):
        answer, sources = answer_question(question.strip())

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "sources": sources}
    )
    st.rerun()
