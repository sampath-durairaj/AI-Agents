import os
from dotenv import load_dotenv
from openai import OpenAI
from tools import calculator


load_dotenv()

api = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api) if api else None

MODEL = "gpt-4.1-mini"

class ScenarioAgent:
    """ Integrate tools (math) and OpenAI (summaries, planning)"""

    def main(self, expression : str) -> str:
        return calculator(expression)

    def summarize(self, text: str) -> str:
        if not api:
            return "Mock Summary: Key points summarized"
        prompt = (
            f"Summarize the text in 3 concise bullet points. Avoid redundancy. Keep it accurate.\n\nText:\n{text}"
        )
        resp = client.responses.create(model=MODEL, input=prompt)
        return resp.output_text.strip()

    def plan(self, goal: str, constraints: str | None = None) -> str:
        if not api:
            return "Mock plan: step 1 -> step 2 -> step 3"
        plan_prompt = (
            "Create a short, actionable plan with 5-7 steps. Each step begins with a verb and includes "
            "the expected outcome. Add a final 'Risks & Mitigations' line.\n\n"
            f"Goal: {goal}\n"
            f"Constraints: {constraints or 'None'}"
        )
        resp = client.responses.create(model=MODEL, input=plan_prompt)
        return resp.output_text.strip()
    