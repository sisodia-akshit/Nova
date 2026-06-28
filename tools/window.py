from tools.base import Tool
import pygetwindow as gw


class WindowTool(Tool):

    name = "window"
    description = "Manage desktop windows."

    def get_capabilities(self):
        return [
            {
                "action": "focus",
                "arguments": {
                    "window": "<window title>"
                }
            }
        ]
        
    def execute(self, action, window=None, **kwargs):
        if action != "focus":
            return {
                "success": False,
                "message": "Unknown window action."
            }

        windows = gw.getWindowsWithTitle(window)

        if not windows:
            return {
                "success": False,
                "message": f'Window "{window}" not found.'
            }

        windows[0].activate()

        return {
            "success": True,
            "message": f'Focused "{window}".'
        }    
    
    def validate(self, action):

        if action["action"] != "focus":
            return False, "Unknown window action."

        if not action.get("window"):
            return False, "Missing window."

        return True, None    