class ContextBuilder:

    def __init__(self, prompt_builder, memory, environment):
        self.prompt_builder = prompt_builder
        self.memory = memory
        self.environment = environment

    def build(self):

        return [
            self.prompt_builder.build(),
            self.environment.build_message(),
            *self.memory.get_messages()
        ]