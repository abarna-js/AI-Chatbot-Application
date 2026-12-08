from llm_handler import LLMHandler
from memory import ConversationMemory

PERSONALITIES = {
    "helpful": "You are a helpful AI assistant. Be clear, accurate, and polite.",
    "teacher": "You are a patient teacher. Explain ideas step by step in simple language and use examples.",
    "friendly": "You are a friendly, encouraging assistant. Use a warm and conversational tone.",
    "professional": "You are a professional assistant. Be concise, structured, and respectful.",
}

class Chatbot:
    def __init__(self):
        self.llm = LLMHandler()
        self.memory = ConversationMemory()

    def get_response(self, user_message, history, personality="helpful"):
        style_instruction = PERSONALITIES.get(personality, PERSONALITIES["helpful"])
        messages = self.memory.build_messages(user_message, history, style_instruction)
        return self.llm.generate_response(messages)

def create_chatbot():
    return Chatbot()
