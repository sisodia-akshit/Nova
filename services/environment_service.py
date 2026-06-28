class EnvironmentService:

    def __init__(self):
        self.open_apps = set()

    def app_opened(self, app):
        self.open_apps.add(app)

    def app_closed(self, app):
        self.open_apps.discard(app)

    def get_context(self):
        return {
            "open_apps": sorted(self.open_apps)
        }
        
    def build_message(self):

        if self.open_apps:

            apps = "\n".join(
                f"- {a}"
                for a in self.open_apps
            )

        else:

            apps = "- None"

        return {
            "role":"system",
            "content":f"""
Current Environment

Open applications

{apps}

Applications listed above are already open.
Do not open them again.
"""
        }
        
    def update(self, action):

        if (
            action["tool"] == "application"
            and action["action"] == "open"
        ):
            self.app_opened(action["app"])