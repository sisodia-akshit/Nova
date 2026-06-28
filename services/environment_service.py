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