from core.action_parser import ActionParser

class Agent:

    def __init__(self, services):
        self.services = services

    def run(self, text):

        memory = self.services.get("memory")
        model = self.services.get("model")
        tool_service = self.services.get("tool")

        memory.add_user(text)

        while True:

            response = model.think(
                memory.get_messages()
            )

            if not response.startswith("ACTION"):

                memory.add_assistant(response)

                return response

            action = ActionParser.parse(response)
            print(action)

            result = tool_service.execute(**action)

            memory.add_tool(result)
        
        # memory.add_assistant(response)
        # return response