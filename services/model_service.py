from core.brain import Brain


class ModelService:

    def __init__(self, tool_service, environment_service):
        self.brain = Brain(tool_service, environment_service)

    def think(self, messages):
        return self.brain.think(messages)

    def get_model_name(self):
        return self.brain.model