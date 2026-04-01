import os
from langchain_ollama import ChatOllama

def get_llm(temperature: float = 0.7):
    return ChatOllama(
        model=os.getenv("OLLAMA_MODEL", "llama3.2"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=temperature,
        num_predict=2048,
    )
