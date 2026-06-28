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

        if action == "type":

            pyautogui.write(text)

            # return f'Typed "{text}".'
            return {
               "success": True,
                "message": f'Typed "{text}".'
            }

        if action == "press":

            pyautogui.press(key)

            # return f'Pressed "{key}".'
            return {
               "success": True,
                "message": f'Pressed "{key}".'
            }

        return {
            "success": False,
            "message": f"Unknown keyboard action: {action}"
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