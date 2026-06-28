from core.action_parser import ActionParser


class DecisionEngine:

    def __init__(self, model, execution_memory, working_memory):
        self.model = model
        self.execution_memory = execution_memory
        self.working_memory = working_memory

    def decide( 
        self,
        task,
        runtime_state,
        memory
    ):
        # messages = [
        #     task.build_message(),
        #     runtime_state.build_message()
        #     # *memory.get_messages()
        # ]
        working_memory = self.working_memory
        
        messages = [
            working_memory.build_message(),
            runtime_state.build_message(),
        ]
        
        observation = self.execution_memory.get()
        
        if observation:
            messages.append({
                "role": "system",
                "content": observation
            })
            
        messages.extend(memory.get_messages())
        
        print("\n========== PROMPT ==========")

        for msg in messages:
            print(msg["role"])
            print(msg["content"])
            print("----------------")

        print("=============================\n")
            
        response = self.model.think(messages).strip()
        
        print("\n========== MODEL RESPONSE ==========")
        print(response)
        print("====================================\n")

        response = response.strip()

        if response.startswith("ACTION"):
            return {
                "type": "action",
                "data": ActionParser.parse(response)
            }

        if response.startswith("RESPONSE"):
            content = (
                response
                .replace("RESPONSE", "", 1)
                .replace("END_RESPONSE", "")
                .strip()
            )       

            return {
                "type": "response",
                "data": content
            }

        return {
            "type": "error",
            "data": f"Invalid model response:\n\n{response}"
        }