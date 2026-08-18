import os,asyncio
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel
from agents import Agent,Runner, function_tool

load_dotenv()

@function_tool
def calc(expr: str):
    import math
    allowed = "0123456789+-*/(). %"
    if any(ch not in allowed for ch in expr):
        return "error"
    try:
        return str(eval(expr, {"__butiltin__" :{} , "math" : math}, {}))
    except Exception as e:
        return f"Error :{e}"

class ReasoningOutput(BaseModel):
    plan : List[str]
    used_tools:List[str]=[]
    answer_draft : str


class ReflectionOutput(BaseModel):
    plan : List[str]
    used_tools:List[str]=[]
    answer_draft : str
    issues: str = ''
    improved_answer: str = ''

reasoner = Agent(
    name="Reasoner",
    instructions=("You are a reasoning agent. Create a short plan, then solve step-by-step." \
    "use the calc tool for arthmetic put the result in answer_draft."),
    tools =[calc],
    output_type=ReasoningOutput,
)
    

reflector = Agent(
    name="Reflector",
    instructions=("You are review and refine the reasons's output.Check logic and math, if wrong fix it"
    "Return a cleaner improved answer. "),
    tools =[calc],
    output_type=ReflectionOutput
)

async def think_then_answer_then_reflect(user_query : str) -> str:
    r1 = await Runner.run(reasoner,user_query)
    draft =r1.final_output_as(ReasoningOutput)
    review_prompt = (
        f"Original question:\n{user_query}\n\n"
        f"Reasoner plan: {draft.plan}\n\n"
        f"Reasoner draft answer : {draft.answer_draft}"
        "Critique and improve"
    )
    r2 = await Runner.run(reflector,review_prompt)
    final =r2.final_output_as(ReflectionOutput)
    print("Reasoner plan ",draft.plan)
    print("Draft Answer ",draft.answer_draft)
    print("Reflection Issue ",final.issues)
    return final.improved_answer

async def main():
    print("Agentkit Think > Answer > Reflect (type exit to quit)")
    while True:
        q = input ("You : ").strip()
        if q.lower() in {'quit', 'exit'}:
            break
        result = await think_then_answer_then_reflect(q)
        print("Agent : ", result)
        print("-"*80)

if __name__ == "__main__":
    asyncio.run(main())

  
