from commands.base import Command

class CalcCommand(Command):
    
    name = "/calc"
    description = "Calculate a mathematical expression"

    def __init__(self, tool_service):
        self.tool_service = tool_service

    def execute(self, args):

        expression = " ".join(args)

        result = self.tool_service.execute(
            "calculator",
            expression=expression
        )

        return str(result)