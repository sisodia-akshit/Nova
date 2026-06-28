from tools.base import Tool
import subprocess


class ApplicationTool(Tool):

    name = "application"
    description = "Open and manage desktop applications"

    APPS = {
        "calculator": "calc.exe",
        "notepad": "notepad.exe",
        "paint": "mspaint.exe",
    }
    
    # def get_actions(self):
    #     return [
    #         "open"
    #     ]

    # def get_targets(self):
    #     return list(self.APPS.keys())
    
    def execute(self, action, app=None, **kwargs):

        if action == "open":

            program = self.APPS.get(app.lower())

            if program is None:
                return f"Unknown application: {app}"

            subprocess.Popen(program)

            return f"{app} opened successfully."

        return "Unknown action."
    
    def get_capabilities(self):

        return [
            {
                "action": "open",
                "arguments": {
                    "app": list(self.APPS.keys())
                }   
            }
        ]
        # return [
        #     {
        #         "action": "open",
        #         "targets": list(self.APPS.keys())
        #     }
        # ]