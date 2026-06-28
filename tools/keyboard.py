from tools.base import Tool
import pyautogui


class KeyboardTool(Tool):

    name = "keyboard"
    description = "Type text and press keys."

    def get_capabilities(self):
        return [
            {
                "action": "type",
                "arguments": {
                    "text": "<string>"
                }
            },
            {
                "action": "press",
                "arguments": {
                    "key": [
                        "enter",
                        "tab",
                        "esc"
                    ]
                }
            }
        ]

    def execute(self, action, text=None, key=None, **kwargs):

        try:

            if action == "type":

                if text is None:
                    return {
                        "success": False,
                        "message": """
Observation

Tool: keyboard
Action: type
Result: failed
Reason: Missing text.
"""
                    }

                pyautogui.write(text)

                return {
                    "success": True,
                    "message": f"""
Observation

Tool: keyboard
Action: type
Text: {text}
Result: success
"""
                }

            elif action == "press":

                if key is None:
                    return {
                        "success": False,
                        "message": """
Observation

Tool: keyboard
Action: press
Result: failed
Reason: Missing key.
"""
                    }

                pyautogui.press(key)

                return {
                    "success": True,
                    "message": f"""
Observation

Tool: keyboard
Action: press
Key: {key}
Result: success
"""
                }

            return {
                "success": False,
                "message": f"""
Observation

Tool: keyboard
Action: {action}
Result: failed
Reason: Unknown keyboard action.
"""
            }

        except Exception as e:

            return {
                "success": False,
                "message": f"""
Observation

Tool: keyboard
Action: {action}
Result: failed
Reason: {e}
"""
            }

    def validate(self, action):

        if action["action"] == "type":

            if not action.get("text"):
                return False, "Missing 'text' argument."

        elif action["action"] == "press":

            if not action.get("key"):
                return False, "Missing 'key' argument."

        else:
            return False, f"Unknown keyboard action '{action['action']}'."

        return True, None