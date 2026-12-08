import os
from openai import OpenAI

class LLMHandler:
    """Connects the application to an OpenAI-compatible chat completion API."""

    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key or api_key == "put_your_api_key_here":
            raise RuntimeError("OPENAI_API_KEY is missing. Configure it in the .env file.")
        self.client = OpenAI(api_key=api_key, timeout=45.0, max_retries=2)
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    def generate_response(self, messages):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7,
        )
        answer = response.choices[0].message.content
        return answer.strip() if answer else "I could not generate a response. Please try again."
