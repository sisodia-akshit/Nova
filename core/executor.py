class Executor:

    def __init__(self, tool_service, runtime_state, execution_memory):
        self.tool_service = tool_service
        self.runtime_state = runtime_state
        self.execution_memory = execution_memory

    def execute(self, action):
        print("Executor received:", action)

        valid, reason = self.tool_service.validate(action)

        if not valid:
            return {
                "success": False,
                "message": f"""
Observation

The action is invalid.

Reason:
{reason}
"""
            }

        result = self.tool_service.execute(**action)
        self.execution_memory.set(
            result["message"]
        )

        return result