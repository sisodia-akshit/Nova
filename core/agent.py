from core.action_parser import ActionParser

class Agent:

    def __init__(self, services):
        self.services = services

    def run(self, text):

        memory = self.services.get("memory")
        model = self.services.get("model")
        tool_service = self.services.get("tool")

        memory.add_user(text)

        MAX_STEPS = 10
        for _ in range(MAX_STEPS):
        # while True:

            response = model.think(
                memory.get_messages()
            ).strip()
            
            print("=== LLM Response ===")
            print(response)
            
            if not response.startswith("ACTION"):

                memory.add_assistant(response)

                return response

            action = ActionParser.parse(response)
            print("=== Parsed Action ===")
            print(action)

            print("=== Executing Tool ===")
            result = tool_service.execute(**action)
            print("=== Tool Result ===")
            print(result)
            
            if (
                action["tool"] == "application"
                and action["action"] == "open"
                and "opened successfully" in result
            ):
                environment = self.services.get("environment")

                environment.app_opened(action["app"])

            memory.add_tool(result)
        
        return "Task stopped because it exceeded the maximum number of steps."
        # memory.add_assistant(response)
        # return response