from tools.base import Tool
import subprocess
import pygetwindow as gw
import time

def find_window(app):

    for window in gw.getAllWindows():

        if app.lower() in window.title.lower():
            return window

    return None

class ApplicationTool(Tool):

    name = "application"
    description = "Open and manage desktop applications"

    APPS = {
        "calculator": "calc.exe",
        "notepad": "notepad.exe",
        "paint": "mspaint.exe",
    }
    
    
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

        # FIRST: Check if already running
        windows = find_window(app)
        if windows:
            try:
                windows.activate()
            except Exception:
                return {
            "success": False,
            "message": f"""
Observation

Tool: application
Action: focus
Application: {app}
Result: failed

Reason:
{e}
"""
                }

            return {
            "success": True,
            "message": f"""
Observation

Tool: application
Action: focus
Application: {app}
Result: success
"""
            }
            
         # SECOND: Launch it    
        subprocess.Popen(program) 
        time.sleep(1)
        
        windows = find_window(app)
        
        if windows:
            try:
                windows.activate()
            except Exception:
                pass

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
        
    def validate(self, action):

        app = action.get("app")

        if not app:
            return False, "Missing app."

        if app not in self.APPS:
            return False, f"Unknown app: {app}"

        return True, None