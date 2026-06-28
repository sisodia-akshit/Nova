class ActionParser:

    @staticmethod
    def parse(text):

        actions = []

        current = None

        for line in text.splitlines():

            line = line.strip()

            if line == "ACTION":
                current = {}
                continue

            if line == "END_ACTION":

                if current:
                    actions.append(current)

                current = None
                continue

            if current is None:
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            current[key.strip()] = value.strip().strip('"')

        return actions