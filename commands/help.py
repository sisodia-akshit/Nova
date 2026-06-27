from commands.base import Command


class HelpCommand(Command):

    name = "/help"
    description = "Show all commands"

    def __init__(self):
        self.registry = None

    def set_registry(self, registry):
        self.registry = registry

    def execute(self, args):

        lines = []

        for command in self.registry.commands.values():
            lines.append(
                f"{command.name:<12} {command.description}"
            )

        return "\n".join(lines)