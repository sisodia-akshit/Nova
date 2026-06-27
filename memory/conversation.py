from memory.storage import load, save

MAX_HISTORY = 20


class ConversationManager:

    def __init__(self):

        history = load()

        if history:
            self.messages = history
        else:
            self.messages = []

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
        if len(self.messages) > MAX_HISTORY:
            self.messages = self.messages[-MAX_HISTORY:]

    def get(self):
        return self.messages

    def clear(self):
        self.messages = []
        save(self.messages)