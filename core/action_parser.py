class ActionParser:

    @staticmethod
    def parse(text):

        lines = text.splitlines()

        action = {}
        collecting = False

        for line in lines:

            line = line.strip()

            if line == "ACTION":
                collecting = True
                continue

            if line == "END_ACTION":
                break

            if not collecting:
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            action[key.strip()] = value.strip().strip('"')

        return action