from tools.application import ApplicationTool
from tools.keyboard import KeyboardTool
from tools.window import WindowTool

class ToolRegistry:

    def __init__(self):

        self.tools = {}

        self.register(ApplicationTool())
        self.register(KeyboardTool())
        self.register(WindowTool())

    def register(self, tool):

        self.tools[tool.name] = tool

    def execute(self, tool_name, **kwargs):

        tool = self.tools.get(tool_name)

        if tool is None:
            raise ValueError(
                f"Tool '{tool_name}' not found."
            )

        return tool.execute(**kwargs)
    
    def get(self, name):
        return self.tools.get(name)
   
    def get_tools(self):
        return list(self.tools.values())    
    