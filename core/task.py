class Task:

    def __init__(self, goal):
        self.goal = goal
        self.completed = False
        self.observations = []

    def observe(self, observation):
        self.observations.append(observation)

        # keep prompt short
        if len(self.observations) > 5:
            self.observations.pop(0)

    def finish(self):
        self.completed = True

    def build_message(self):

        if self.observations:
            history = "\n\n".join(self.observations)
        else:
            history = "No actions have been completed yet."

        return {
            "role": "system",
            "content": f"""
Current Goal

{self.goal}

Completed Steps

{history}

Decide ONLY the next action needed to complete the goal.
Do not repeat actions that already succeeded.
"""
        }