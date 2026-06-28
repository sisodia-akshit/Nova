from core.config import BASE_PROMPT

class PromptBuilder:

    def __init__(self, tool_service, environment_service):
        self.tool_service = tool_service
        self.environment_service = environment_service

    def build(self):

        prompt = BASE_PROMPT
        
        prompt += "\nCurrent Environment\n"
        
        environment = self.environment_service.get_context()
        
        apps = environment["open_apps"]
        
        if apps:

            prompt += "\nOpen Applications:\n"

            for app in apps:

                prompt += f"- {app}\n"

        else:
            prompt += "\nOpen Applications:\n- None\n"
            
            

        prompt += "\n\nAvailable capabilities:\n\n"

        for tool in self.tool_service.get_tools():

            prompt += f"""
Tool: {tool.name}
Description: {tool.description}

"""

            for capability in tool.get_capabilities():

                prompt += f"\nAction: {capability['action']}\n"

                prompt += "\nArguments:\n"

                for arg, values in capability["arguments"].items():

                    prompt += f"\n{arg}:\n"

                    if isinstance(values, list):

                        for value in values:
                            prompt += f"- {value}\n"

                    else:

                        prompt += f"- {values}\n"
        prompt += """

Action format:

ACTION
tool=<tool_name>
action=<action_name>

# Additional arguments depend on the tool.

END_ACTION
"""

        prompt += """

Rules

1. Think step by step.
2. Output ONLY ONE action per response.
3. Wait for the runtime to execute that action.
4. After receiving the tool result, decide the next action.
5. Never output multiple ACTION blocks.
6. When the task is complete, answer normally.
7. Never invent tools or applications.
"""
        prompt += """
        
Examples

User:
Open calculator

Assistant:

ACTION
tool=application
action=open
app=calculator
END_ACTION

-----------------------

User:
Type Hello World

Assistant:

ACTION
tool=keyboard
action=type
text=Hello World
END_ACTION

-----------------------

User:
Press Enter

Assistant:

ACTION
tool=keyboard
action=press
key=enter
END_ACTION
"""

        return {
            "role": "system",
            "content": prompt
        }