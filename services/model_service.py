from core.brain import Brain


class ModelService:

    def __init__(self):
        self.brain = Brain()

    def chat(self, messages):
        return self.brain.chat(messages)

    def get_model_name(self):
        return self.brain.model