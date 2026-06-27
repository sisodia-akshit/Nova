import ollama
from core.config import MODEL


class Brain:
    def __init__(self):
        self.model = MODEL

    def chat(self, messages):

        response = ollama.chat(
            model=self.model,
            messages=messages
        )

        return response["message"]["content"]