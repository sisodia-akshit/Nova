from tools.registry import ToolRegistry


class ToolService:

    def __init__(self):
        self.registry = ToolRegistry()

    def execute(self, tool, **kwargs):
        # return self.registry.execute(
        #     tool_name,
        #     **kwargs
        # )
        selected_tool = self.registry.get(tool)
        
        if selected_tool is None:
            return f"Unknown tool: {tool}"

        return selected_tool.execute(**kwargs)
        
    def get_tools(self):
        return self.registry.get_tools()        