"""
Memory helper to be used by the app to maintain short-term conversation state.
"""
from langchain_community.chat_message_histories import ChatMessageHistory

def get_memory():
    # ConversationBufferMemory was removed in LangChain 1.0; use the
    # community chat-message history as a lightweight replacement.
    return ChatMessageHistory()