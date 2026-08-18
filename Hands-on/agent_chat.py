import os, json, asyncio
from dotenv import load_dotenv
from typing import Any, Dict, List, Optional
from datetime import datetime, timezone
from agents import Agent, Runner

load_dotenv()


if not os.getenv("OPENAI_API_KEY"):
    raise SystemExit("No API Key")

CONTEXTS ={
    "mcp://notes/paris-brief":(
        "Context : Plan a simple half-day near the Louvre in Paris."
        "Keep it walkable, brief, and practical "
    )
}

def resolve_context(refs : Optional[list[str]]) -> str:
    refs = refs or []
    return "\n".join(CONTEXTS.get(r,"") for r in refs if r in CONTEXTS)

def make_envelop(sender : str, receipt :str, content : Dict[str, Any], 
                 context_refs: Optional[List[str]]=None) ->Dict[str, Any]:
    return {
        "type" : "mcp.message",
        "timestamp" : datetime.now(timezone.utc).isoformat(),
        "sender": sender,
        "receipient" : receipt,
        "content" : content,
        "context_refs" : context_refs
    }

def pretty(obj : Any) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False)

planner = Agent(
    name = "planner",
    instructions= "you plan short travel itineraries clearly and briefly"
)

critic = Agent(
    name ="Critic",
    instructions="You suggest exactly one improvement and provide a concise final plan"

)

async def ask_json(agent : Agent, task_text : str, context_refs : Optional[List[str]],
                   schema_hint: str) ->Dict[str,any]:
    context_text = resolve_context(context_refs)
    system_rules=(
        "Reply only with valid JSON and no extra words, no markdown, no code fences" \
        "Your json MUST match the required keys and keep value shorts"
    )

    prompt =(
        f"{context_text}\n\n Task : {task_text}\n\n Reply format (JSON) only : {schema_hint}"
        if context_text else 
        f"Task:{task_text}\n\nREPLY FORMAT (JSON) ONLY :{schema_hint}"
    )

    temp_agent = Agent(name=agent.name, instructions=system_rules)
    result = await Runner.run(temp_agent,prompt)
    text = (result.final_output or "").strip()

    try:
        return json.loads(text)
    except Exception:
        return {"_raw_text": text}

async def main():
    print("Starting two agent JSON exchange...")

    refs =["mcp://notes/paris-brief"]
    seed_task ="Create a 3-step half day plan neaer the Louvre  starting 10:00 AM"

    planner_schema ='{"plan":[{"time":"HH:MM","activity":"string"}]}'
    critic_schema= '{"improvement":"string", "final_plan":[{"time":"HH:MM","activity":"string"}] }"'
    confirm_schema='{"confirmation":"string"}'

    planner_json =await ask_json(planner, seed_task, refs, planner_schema)
    env1=make_envelop("Planner","Critic", planner_json, refs)
    print("planner-> critic ")
    print(pretty(env1),"\n")

    critic_task ="You receive a JSON with field 'plan' (array of steps) " \
    "Suggest exactly one improvement (short, specific) , then output final_plan " \
    "Input json \n "+pretty(planner_json)


    critic_json =await ask_json(critic, critic_task, refs, critic_schema)
    env2=make_envelop("Critic","Planner", critic_json, refs)
    print("Critic -> Planner ")
    print(pretty(env2),"\n")

    #Confirm Task
    confirm_task ="You receive a JSON with 'improvement' and  'final_plan' (array of steps) " \
        "Confirm to the user in one short sentence in Confirmation  " \
        "Input json \n "+pretty(critic_json)
    
    
    confirm_json =await ask_json(planner, confirm_task, refs, confirm_schema)
    env3=make_envelop("Planner","User", confirm_json, refs)
    print("Planner -> User ")
    print(pretty(env3),"\n")

    print("Done.  Simulated two agent exchanging JSON with shared MCP-style context")
if __name__ == "__main__":
    asyncio.run(main())