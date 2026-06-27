
class Assistant:

    def __init__(self, services):

        self.services = services

    def process(self, text):

        command_service = self.services.get("commands")

        handled, result = command_service.process(text)

        if handled:
            return result
        
        agent = self.services.get("agent")
        
        return agent.run(text)

        # memory = self.services.get("memory")

        # model = self.services.get("model")

        # memory.add_user(text)

        # answer = model.chat(
        #     memory.get_messages()
        # )

        # memory.add_assistant(answer)

        # return answer
