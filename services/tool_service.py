from tools.registry import ToolRegistry


class ToolService:

    def __init__(self):
        self.registry = ToolRegistry()

    def execute(self, tool_name, **kwargs):
        return self.registry.execute(
            tool_name,
            **kwargs
        )
        
    def get_tools(self):
        return self.registry.get_tools()        