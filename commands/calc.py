from commands.base import Command

class CalcCommand(Command):

    def __init__(self, tool_service):
        self.tools = tool_service

    def execute(self, args):

        expression = " ".join(args)

        result = self.tools.execute(
            "calculator",
            expression=expression
        )

        return str(result)