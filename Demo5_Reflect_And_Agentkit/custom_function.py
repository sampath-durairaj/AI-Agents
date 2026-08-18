import os
from dotenv import load_dotenv
from agents import Agent,Runner, function_tool
import asyncio

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise SystemError("No API Key")

@function_tool
def add_number(a : float, b: float) -> str:
    """ Add two numbers and return sum of these number """
    try:
        sum = a+b
    except Exception:
        return " Error in sum of two numbers"
    return "Sum of two number is {sum}"
@function_tool
def translate_text(text : str, language:str) -> str:
    """ Translate 'Hello World' into es/fr/de (demo only)"""

    supported ={
        "german":"hallo welt",
        "spanish":"hola mundo"
    }
    code = (language or "").lower().strip()
    return supported[code] if text.strip().lower()=='hello world' else "[Demo translator only support Hello world]"

assistant = Agent(
    name="UtilityAgent",
    instructions="You are a helpful assistant and use the tools when needed",
    tools =[add_number,translate_text],
)

async def main():
    while True:
        user_input = input("Your : ").strip()
        if not user_input:
            continue

        if user_input.lower() in {'exit'}:
            print(":bye")
            break

        try:
            result = await Runner.run(assistant,user_input)
            print("Agent ", result.final_output, "\n")
        except Exception:
            print("somethis worng")

                  
if __name__ == "__main__":
    asyncio.run(main())


    


        