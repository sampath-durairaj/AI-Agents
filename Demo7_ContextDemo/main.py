from agent import Agent
from utils import log_step

def main():
    log_step("MCP Context Management Demo","Demonstrating structured context sharing")
    agnet = Agent()
    while True:
        prompt = input("Enter a command ").strip()
        if prompt.lower() =="exit":
            break
        agnet.process_prompt(prompt)

    log_step("Demo complete")

    
if __name__ == "__main__":
    main()