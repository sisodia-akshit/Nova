from core.action_parser import ActionParser

class Agent:

    def __init__(self, services):
        self.services = services

    def run(self, text):

        memory = self.services.get("memory")
        model = self.services.get("model")
        executor = self.services.get("executor")
        # tool_service = self.services.get("tool")
        # environment = self.services.get("environment")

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
            
            result = executor.execute(action)
            memory.add_tool(result["message"])
            
            if not result["success"]:
                continue

        return "Task stopped because it exceeded the maximum number of steps."