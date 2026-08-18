from tools import calculator
from memory import Memory
from utils import log_step

class SimpleAgent:
    def __init__(self):
        self.memory = Memory()

    def process_prompt(self, prompt : str )->str:

        #Step 1 . Receive Prompt
        log_step("Step 1 : Received Prompt ", prompt)

        self.memory.remember("user", prompt)

        #Step 2 - Choose Tool
        if any(op in prompt for op in ["+","-","*","/","(",")"]):
            tool_name ="Calculator"
            result = calculator(prompt)
        else:
            tool_name = "Echo"
            result =f"I Received your prompt: '{prompt}'"

        log_step("step 2: Using tool", tool_name )
        self.memory.remember("tool",tool_name)

        #Step 3Produce Output

        log_step("step 3 Processing output ", result)
        self.memory.remember("assistant", result)

        return result

    def show_mem(self):
        log_step("Memory Snapshot ", str(self.memory.recall()))

        


