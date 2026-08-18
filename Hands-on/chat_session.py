import os
from openai import OpenAI
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY") 

os.environ["OPENAI_API_KEY"] = api_key


if not os.getenv("OEPNAI_API_KEY"):
    raise SystemExit("No API Key")

assistant = Agent(
    name="HelperBot",
    instructions=("You are a Friendly assistant and answer clearly"),
)

async def main():
    print("Agent Kit is ready")
    while True:
        try:
            user_msg =input("You:  ").strip()
        except (EOFError, KeyboardInterrupt):
            print("Bye")
            break

        if user_msg.lower() in {"exit","quit"}:
            print("Bye")
            break

        if not user_msg:
            continue
        try:
            result = await Runner.run(assistant, user_msg)
            print("BOT : ", result.final_output, "\n")
        except Exception as e:
            print("error")

if __name__ == "__main__":
    asyncio.run(main())

        
