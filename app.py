import streamlit as st
from langchain_ollama import OllamaLLM

st.title("LangChain + Ollama Demo")

llm = OllamaLLM(model="llama3")

question = st.text_input("Ask a question")

if question:
    response = llm.invoke(question)
    st.subheader("Answer")
    st.write(response)
