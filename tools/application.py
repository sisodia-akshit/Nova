from tools.base import Tool
import subprocess
import pygetwindow as gw
import time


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

        if action != "open":
            return {
                "success": False,
                "message": "Unknown application action."
            }

        if app is None:
            return {
                "success": False,
                "message": "Missing application name."
            }

        program = self.APPS.get(app.lower())

        if program is None:
            return {
                "success": False,
                "message": f"Unknown application: {app}"
            }

        subprocess.Popen(program)
        time.sleep(1)   # temporary
        windows = gw.getWindowsWithTitle("Notepad")
        if windows:
            windows[0].activate()

        return {
            "success": True,
            "message": f"""
    Observation

    Tool: application

    Action: open

    Application: {app}

    Result: success
    """
        }
    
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
        
    def validate(self, action):

        app = action.get("app")

        if not app:
            return False, "Missing app."

        if app not in self.APPS:
            return False, f"Unknown app: {app}"

        return True, None