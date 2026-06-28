class Executor:

    def __init__(self, tool_service, environment):
        self.tool_service = tool_service
        self.environment = environment

    def execute(self, action):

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

        if result["success"]:
            self.environment.update(action)

        return result