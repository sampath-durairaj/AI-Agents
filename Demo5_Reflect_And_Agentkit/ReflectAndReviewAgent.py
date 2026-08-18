import os
import sys
from dotenv import load_dotenv
from agents import Agent,Runner

load_dotenv()

draft_agent = Agent(
    name="Draft Agent",
    instructions=(
        "You are precise problem solver"
        "Given a task, provide a short logical answer with reasoning"
        "End with Answer : <your answer>"
    )
)

reflect_agent = Agent(
    name="Reflect Agent",
    instructions=(
        "Review given answer carefully. "
        "If there are facual or calculaton error, identify and clearly."
        "If the answer correct say no issue found"
        "Then give one short improvement suggesion if possible"
    )
)

revise_agent = Agent(
    name="Revise Agent",
    instructions=(
        "Revise the original answer based on the feedback."
        "Fix any detected issues. Keep the reaoning short."
        "Return only two lines. "
        "1. A short summary of what was fixed "
        "2. fianl answer : <your result>"
    )
)

def reflect_and_revise(task:str) -> str:
    """Run the 3-step reflect and revise workflow for a single task """

    draft_result = Runner.run_sync(draft_agent, task)
    draft_output = draft_result.final_output

    reflection_result = Runner.run_sync(reflect_agent, draft_output)
    feedback = reflection_result.final_output

    comined_input = f"Original answer :\n {draft_output}\n\n Feedback : {feedback}"

    revision_result = Runner.run_sync(revise_agent, comined_input)
    return revision_result.final_output

if __name__=="__main__":
    if len(sys.argv)<2:
        print("Please provide a task to solve")
        print("Example : python ReflectAndReviewAgnet.py \"Find the sum of hours for 5 days")
        sys.exit(1)
    task = "".join(sys.argv[1:])

    print(f"\nRunning  Reflect and Revise on task{task}\n")
    print(reflect_and_revise(task=task))








