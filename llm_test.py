from langchain_ollama import OllamaLLM

# Create LLM instance
llm = OllamaLLM(model="llama3")

# Ask a question
question = "Explain LangChain in simple terms for a beginner."
response = llm.invoke(question)

print("Question:")
print(question)
print("\nAnswer:")
print(response)