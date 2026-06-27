from commands.base import Command


class ClearCommand(Command):

    name = "/clear"
    description = "Clear conversation"

    def __init__(self, memory_service):
        self.memory = memory_service

    def execute(self, args):

        self.memory.clear()

        return "Conversation cleared."