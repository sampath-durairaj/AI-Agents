from openai import OpenAI
from dotenv import load_dotenv
import os
import asyncio
from agents import Agent, Runner

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY") or os.getenv("OEPNAI_API_KEY")

if not api_key:
    print("No API Key defined")
    exit()
else:
    os.environ["OPENAI_API_KEY"] = api_key
    print("API key defined")

my_agent = Agent(
    
    name="HelperBot",
    instructions=("You are a friendly assistant and amswer simply and clearly"),
)

async def main():
    user_message="What is the capital of France"
    result = await Runner.run(my_agent, user_message)
    print("USER ", user_message)
    print("result ", result)

if __name__ == "__main__":
    asyncio.run(main()) 