class ActionParser:

    @staticmethod
    def parse(text):

        action = {}

        for line in text.splitlines():

            line = line.strip()

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            action[key.strip()] = value.strip()

        return action