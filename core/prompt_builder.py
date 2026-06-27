from core.config import BASE_PROMPT

class PromptBuilder:

    def __init__(self, tool_service):

        self.tool_service = tool_service

    def build(self):

        prompt = BASE_PROMPT

        prompt += "\n\nAvailable capabilities:\n\n"

        for tool in self.tool_service.get_tools():

            prompt += f"""
Tool: {tool.name}
Description: {tool.description}

"""

            for capability in tool.get_capabilities():

                prompt += f"""
Action: {capability['action']}

Targets:
"""

                for target in capability["targets"]:

                    prompt += f"- {target}\n"

        prompt += """

Action format:

ACTION
tool=application
action=open
target=calculator
END_ACTION
"""

        prompt += """

Rules

1. If the user requests an action, respond ONLY with an ACTION block.
2. Do not explain the action.
3. Do not answer before the action is executed.
4. Only use tools and targets listed above.
5. Never invent new tools or targets.
"""
        prompt += """

Examples

User:
Open calculator

Assistant:
ACTION
tool=application
action=open
target=calculator
END_ACTION

User:
Launch notepad

Assistant:
ACTION
tool=application
action=open
target=notepad
END_ACTION

User:
What is Python?

Assistant:
Python is a programming language.
"""

        return {
            "role": "system",
            "content": prompt
        }