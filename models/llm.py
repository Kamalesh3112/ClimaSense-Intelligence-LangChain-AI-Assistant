"""
LLM wrapper using LangChain ChatOpenAI (configured for a Groq/OpenAI-compatible
endpoint, e.g. llama-3.3-70b-versatile on Groq).
"""
from langchain_openai import ChatOpenAI
from config.config import OPENAI_API_KEY, OPENAI_API_BASE, OPENAI_API_MODEL

def get_llm(temperature: float = 0.2, max_tokens: int = 1024):
    """
    Returns a LangChain ChatOpenAI instance configured for your model.
    """
    if not OPENAI_API_KEY:
        raise EnvironmentError("OPENAI_API_KEY not set in environment")
    llm = ChatOpenAI(
        api_key=OPENAI_API_KEY,
        base_url=OPENAI_API_BASE,
        model=OPENAI_API_MODEL,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return llm