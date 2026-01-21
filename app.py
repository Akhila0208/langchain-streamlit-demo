import streamlit as st
from langchain_ollama import OllamaLLM

st.set_page_config(page_title="LangChain + Ollama Demo")

st.title("LangChain Chat App")

llm = OllamaLLM(model="llama3")

user_question = st.text_input("Ask a question:")

if user_question:
    response = llm.invoke(user_question)
    st.subheader("Answer:")
    st.write(response)
