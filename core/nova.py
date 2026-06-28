from core.assistant import Assistant

from services.service_container import ServiceContainer
from services.memory_service import MemoryService
from services.model_service import ModelService
from services.command_service import CommandService
from services.tool_service import ToolService
from services.environment_service import EnvironmentService
from core.agent import Agent
from core.executor import Executor

class Nova:

    def __init__(self):
        
        self.services = ServiceContainer()

        # Create services
        tool = ToolService()
        environment = EnvironmentService()
        executor = Executor(tool, environment)
        memory = MemoryService()
        model = ModelService(tool, environment)
        
        # Commands Service
        commands = CommandService(
            memory,
            model
            )
        
        agent = Agent(self.services)

     
        # Register services FIRST 
        self.services.register("memory", memory)
        self.services.register("model", model)
        self.services.register("tool", tool)
        self.services.register("environment", environment)
        self.services.register("executor", executor)
        
        
        self.services.register("commands", commands)
        
        self.services.register("agent", agent)

        # Create assistant
        self.assistant = Assistant(self.services)
        
    def process(self, text):
        return self.assistant.process(text)

    def run(self):

        print("=" * 50)
        print("Nova AI")
        print("=" * 50)

        while True:

            user = input("\nYou: ")

            response = self.process(user)

            print(f"\nNova: {response}")