from abc import ABC, abstractmethod


class Tool(ABC):

    name = ""
    description = ""

    def capabilities(self):
        return []

    @abstractmethod
    def execute(self, **kwargs):
        pass