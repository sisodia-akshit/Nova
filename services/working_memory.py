from memory.working_memory import WorkingMemory


class WorkingMemoryService:

    def __init__(self):
        self.memory = WorkingMemory()

    def start(self, goal):
        self.memory.start(goal)

    def add_observation(self, observation):
        self.memory.add_observation(observation)

    def build_message(self):
        return self.memory.build_message()

    def reset(self):
        self.memory.reset()