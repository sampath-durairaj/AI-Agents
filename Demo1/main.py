from agent import IntegratedAgent

def main():
    agent = IntegratedAgent()

    print("Intgrated  Agent ready Type 'quit' to exit")
    while True:
        user_input = input("You : ")
        if user_input.lower() in ['exit','quit']:
            break
        reply = agent.process(user_input)
        print(f"Reply {reply}")

if __name__ == "__main__":
    main()