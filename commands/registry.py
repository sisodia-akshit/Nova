from commands.help import HelpCommand
from commands.clear import ClearCommand
from commands.model import ModelCommand
from commands.exit import ExitCommand
from commands.calc import CalcCommand
from commands.calculator import OpenCalculatorCommand


class CommandRegistry:

    def __init__(
        self,
        memory_service,
        model_service,
        tool_service
    ):

        self.commands = {}

        help_command = HelpCommand()

        self.register(help_command)
        self.register(ClearCommand(memory_service))
        self.register(ModelCommand(model_service))
        self.register(CalcCommand(tool_service))
        self.register(OpenCalculatorCommand(tool_service))
        self.register(ExitCommand())

        help_command.set_registry(self)

    def register(self, command):
        self.commands[command.name] = command

    def execute(self, text):

        if not text.startswith("/"):
            return False, None

        parts = text.split()

        command = self.commands.get(parts[0])

        if command is None:
            return True, f"Unknown command: {parts[0]}"

        return True, command.execute(parts[1:])