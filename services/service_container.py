class ServiceContainer:

    def __init__(self):
        self._services = {}

    def register(self, name, service):

        if name in self._services:
            raise ValueError(
                f"Service '{name}' is already registered."
            )

        self._services[name] = service

    def get(self, name):

        service = self._services.get(name)

        if service is None:
            raise ValueError(
                f"Service '{name}' is not registered."
            )

        return service