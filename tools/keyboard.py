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

            return f'Typed "{text}".'

        if action == "press":

            pyautogui.press(key)

            return f'Pressed "{key}".'

        return f"Unknown keyboard action: {action}"