class ExecutionMemory:

    def __init__(self):
        self.last_observation = None

    def set(self, observation):
        self.last_observation = observation

    def get(self):
        return self.last_observation

    def clear(self):
        self.last_observation = None