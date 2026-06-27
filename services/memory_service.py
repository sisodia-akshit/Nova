from memory.conversation import ConversationManager


class MemoryService:

    def __init__(self):
        self.manager = ConversationManager()

    def add_user(self, message):
        self.manager.add("user", message)

    def add_assistant(self, message):
        self.manager.add("assistant", message)
        
    def add_tool(self, message):
        self.manager.add("tool", message)

    def get_messages(self):
        return self.manager.get()

    def clear(self):
        self.manager.clear()