from commands.base import Command


class ModelCommand(Command):

    name = "/model"
    description = "Show current model"

    def __init__(self, model_service):
        self.model = model_service

    def execute(self, args):

        return self.model.get_model_name()