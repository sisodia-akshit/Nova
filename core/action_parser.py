class ActionParser:

    @staticmethod
    def parse(text):

        action = {}

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            if line in ("ACTION", "END_ACTION"):
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            action[key.strip()] = value.strip().strip('"')

        return action