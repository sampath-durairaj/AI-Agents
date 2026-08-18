from agent import SimpleAgent

from utils import log_step

def main():
    log_step("Agent Flow Demo", "Prompt --> Tool ---> Memory --->Output")
    agent = SimpleAgent()
    while True:
        try:
            prompt = input("\nEnter your prompt (or type exit): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if prompt.lower() == 'exit':
            break

        output = agent.process_prompt(prompt)
        print(f"Agent output ", {output})
        agent.show_mem()

    log_step("Demo Completed", "")

if __name__ == "__main__":
    main()