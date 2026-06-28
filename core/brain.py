import ollama

from core.config import MODEL
from core.prompt_builder import PromptBuilder


class Brain:
    def __init__(self, tool_service, environment_service):
        self.model = MODEL
        self.prompt_builder = PromptBuilder(tool_service, environment_service)
    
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

# class Brain:

#     def __init__(self, context_builder):

#         self.context_builder = context_builder

#     def think(self):

#         response = ollama.chat(
#             model=self.model,
#             messages=self.context_builder.build()
#         )

#         return response["message"]["content"]