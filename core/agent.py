from core.action_parser import ActionParser

class Agent:

    def __init__(self, services):
        self.services = services

    def run(self, text):

        memory = self.services.get("memory")
        model = self.services.get("model")
        tool_service = self.services.get("tool")

        memory.add_user(text)

        response = model.think(
            memory.get_messages()
        )

        if response.startswith("ACTION"):

            action = ActionParser.parse(response)
            print(action)
            
            result = tool_service.execute(
                "application",
                action="open",
                app=action["target"]
            )
            memory.add_tool(result)
            
            final_response = model.think(
                memory.get_messages()
            )
            # print(final_response)
            
            # memory.add_assistant(final_response)
            
            return final_response
        
        memory.add_assistant(response)
        return response