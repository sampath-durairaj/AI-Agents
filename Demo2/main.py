from agent import ScenarioAgent
from scenarios import run_math_scenario, run_summary_scenario, run_planning_scenario

def main():
    agent = ScenarioAgent()
    print("Real world scenarios Demo ")

    run_math_scenario(agent)
    run_summary_scenario(agent)
    run_planning_scenario(agent)

    print("All scenario completed")

if __name__ == "__main__":
    main()