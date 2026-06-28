class WorkingMemory:

    def __init__(self):
        self.reset()

    def reset(self):
        self.goal = None
        self.observations = []

    def start(self, goal):
        self.reset()
        self.goal = goal

    def add_observation(self, observation):
        self.observations.append(observation)

        # keep only the latest observations
        if len(self.observations) > 10:
            self.observations.pop(0)

    def build_message(self):

        if self.observations:
            observations = "\n\n".join(self.observations)
        else:
            observations = "No observations yet."

        return {
            "role": "system",
            "content": f"""
Current Goal

{self.goal}

Observations

{observations}
"""
        }