from commands.base import Command

class OpenCalculatorCommand(Command):

    name = "/calculator"
    description = "Open Windows Calculator"

    def __init__(self, tool_service):
        self.tool_service = tool_service

    def execute(self, args):

        return self.tool_service.execute(
            "application",
            action="open",
            app="calculator"
        )