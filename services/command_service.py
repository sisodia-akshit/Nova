from commands.registry import CommandRegistry


class CommandService:

    def __init__(
        self,
        memory_service,
        model_service,
        tool_service
    ):

        self.registry = CommandRegistry(
            memory_service,
            model_service,
            tool_service
        )

    def process(self, text):
        return self.registry.execute(text)