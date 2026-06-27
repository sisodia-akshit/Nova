from core.config import SYSTEM_PROMPT
from memory.storage import load, save

MAX_HISTORY = 20


class ConversationManager:

    def __init__(self):

        history = load()

        if history:
            self.messages = history
        else:
            self.messages = [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                }
            ]

    def add(self, role, content):

        self.messages.append(
            {
                "role": role,
                "content": content
            }
        )

        self.trim()

        save(self.messages)

    def trim(self):

        system = self.messages[0]

        history = self.messages[1:]

        if len(history) > MAX_HISTORY:
            history = history[-MAX_HISTORY:]

        self.messages = [system] + history

    def get(self):
        return self.messages

    def clear(self):

        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

        save(self.messages)