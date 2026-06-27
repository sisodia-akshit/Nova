from tools.base import Tool

class CalculatorTool(Tool):

    name = "calculator"
    description = "Performs mathematical expressions"

    def execute(self, expression):
        print(f"[CalculatorTool] Executing: {expression}")
        return eval(expression)