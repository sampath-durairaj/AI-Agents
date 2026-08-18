from agent_debugger import AgentDeugger
from evaluation_utils import evaluate_accuracy, sugest_improvement

def main():
    agent = AgentDeugger()
    print("Interactive Agent Debuging Demo ")
    print("type 'exit' to quit ")

    while True:
        query =input("Enter your query ").strip()
        if query.lower() in ['exit', 'quit']:
            break
        response  = agent.ask(query)
        expected = input("Enter expected answer ").strip()

        if expected:
            score = evaluate_accuracy(expected, response)
            sugest_improvement(response)
        else:
            print("skipping accuracy evaluation")

        agent.debug_last()

if __name__ == "__main__":
    main()