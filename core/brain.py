import ollama

from core.config import MODEL
from core.prompt_builder import PromptBuilder


class Brain:
    def __init__(self, tool_service):
        self.model = MODEL
        self.prompt_builder = PromptBuilder(tool_service)

    # def chat(self, messages):

    #     response = ollama.chat(
    #         model=self.model,
    #         messages=messages
    #     )

    #     return response["message"]["content"]
    
    def think(self, messages):

        system_prompt = self.prompt_builder.build()
        
        response = ollama.chat(
            model=self.model,
            messages=[
                system_prompt,
                *messages
            ]
        )

        return response["message"]["content"]