from core.assistant import Assistant

from services.service_container import ServiceContainer
from services.memory_service import MemoryService
from services.working_memory import WorkingMemoryService
from services.model_service import ModelService
from services.command_service import CommandService
from services.tool_service import ToolService
from services.runtime_state import RuntimeState
from core.agent import Agent
from core.executor import Executor
from core.decision_engine import DecisionEngine
from memory.execution_memory import ExecutionMemory

class Nova:

    def __init__(self):
        
        self.services = ServiceContainer()

        # Create services
        tool = ToolService()                    #service
        runtime_state = RuntimeState()          #service
        execution_memory = ExecutionMemory()    #memory
        executor = Executor(tool, runtime_state, execution_memory)  #core
        memory = MemoryService()                #service
        working_memory = WorkingMemoryService() #service
        model = ModelService(tool, runtime_state) #service
        decision_engine = DecisionEngine(model, execution_memory, working_memory) #core
        
        # Commands Service
        commands = CommandService(memory, model) #service
     
        # Register services FIRST 
        self.services.register("memory", memory)
        self.services.register("working_memory", working_memory)
        self.services.register("model", model)
        self.services.register("tool", tool)
        self.services.register("runtime_state", runtime_state)
        self.services.register("executor", executor)
        self.services.register("decision_engine",decision_engine)
        self.services.register("execution_memory",execution_memory)
        
        
        self.services.register("commands", commands)
        
        agent = Agent(self.services)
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