from tools.registry import ToolRegistry


class ToolService:

    def __init__(self):
        self.registry = ToolRegistry()


    def get_tools(self):
        return self.registry.get_tools()   
         
    

    def execute(self, tool, **kwargs):

        selected_tool = self.registry.get(tool)

        if selected_tool is None:
            return {
                "success": False,
                "message": f"Unknown tool '{tool}'."
            }

        return selected_tool.execute(**kwargs)
    
    
    def validate(self, action):
        tool = self.registry.get(action["tool"])

        if tool is None:
            return False, f"Unknown tool '{action['tool']}'."

        return tool.validate(action)
