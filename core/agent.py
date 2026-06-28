from core.action_parser import ActionParser
from core.task import Task

class Agent:

    def __init__(self, services):
        self.services = services

    def run(self, text):

        memory = self.services.get("memory")
        # model = self.services.get("model")
        decision_engine = self.services.get("decision_engine")
        executor = self.services.get("executor")
        # tool_service = self.services.get("tool")
        runtime_state = self.services.get("runtime_state")
        working_memory = self.services.get("working_memory")

        task = Task(text)
        working_memory.start(text)
        memory.add_user(text)

        MAX_STEPS = 10
        for _ in range(MAX_STEPS):
        # while True:
            
            decision = decision_engine.decide(
                task,
                runtime_state,
                memory
            )

            if decision["type"] == "response":

                memory.add_assistant(
                    decision["data"]
                )

                return decision["data"]
            
            if decision["type"] == "error":

                print(decision["data"])

                continue

            actions = decision["data"]

            for action in actions:

                print("=== Parsed Action ===")
                print(action)

                result = executor.execute(action)

                # memory.add_tool(result["message"])
                # task.observe(result["message"])
                working_memory.add_observation(
                    result["message"]
                )

                if not result["success"]:
                    break
            
            # memory.add_tool(result["message"])
            # task.observe(result["message"])
            working_memory.add_observation(
                result["message"]
            )
            
            if not result["success"]:
                continue

        return "Task stopped because it exceeded the maximum number of steps."