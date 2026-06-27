from tools.base import Tool

class CalculatorTool(Tool):

    name = "calculator"
    description = "Evaluate mathematical expressions"

    def execute(self, expression):

        return eval(expression)