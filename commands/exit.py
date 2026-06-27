from commands.base import Command


class ExitCommand(Command):

    name = "/exit"
    description = "Exit Nova"

    def execute(self, args):
        raise SystemExit