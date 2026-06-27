from tools.calculator import CalculatorTool
from tools.application import ApplicationTool

class ToolRegistry:

    def __init__(self):

        self.tools = {}

        self.register(CalculatorTool())
        self.register(ApplicationTool())

    def register(self, tool):

        self.tools[tool.name] = tool

    def execute(self, tool_name, **kwargs):

        tool = self.tools.get(tool_name)

        if tool is None:
            raise ValueError(
                f"Tool '{tool_name}' not found."
            )

        return tool.execute(**kwargs)
   
    def get_tools(self):
        return list(self.tools.values())    
    