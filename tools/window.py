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

    def _find_window(self, title):

        title = title.lower()

        for window in gw.getAllWindows():

            if title in window.title.lower():
                return window

        return None

    def execute(self, action, window=None, **kwargs):

        if action != "focus":
            return {
                "success": False,
                "message": """
Observation

Tool: window
Action: focus
Result: failed
Reason: Unknown window action.
"""
            }

        if not window:
            return {
                "success": False,
                "message": """
Observation

Tool: window
Action: focus
Result: failed
Reason: Missing window title.
"""
            }

        target = self._find_window(window)

        if target is None:
            return {
                "success": False,
                "message": f"""
Observation

Tool: window
Action: focus
Window: {window}
Result: failed
Reason: Window not found.
"""
            }

        try:
            target.activate()

        except Exception as e:
            return {
                "success": False,
                "message": f"""
Observation

Tool: window
Action: focus
Window: {window}
Result: failed
Reason: {e}
"""
            }

        return {
            "success": True,
            "message": f"""
Observation

Tool: window
Action: focus
Window: {target.title}
Result: success
"""
        }

    def validate(self, action):

        if action["action"] != "focus":
            return False, "Unknown window action."

        if not action.get("window"):
            return False, "Missing window."

        return True, None