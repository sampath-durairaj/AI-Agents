import os
from agents import Agent, Runner, function_tool
import asyncio
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    SystemError("No api defined")

@function_tool
def add_numbers(a : float,  b : float) -> str:
    """ Add two nunbers and return result number """
    print("[DISPATCH] ->add_nubers called")
    sum = a + b
    return "Sum of two number is {sum}"

@function_tool
def translate(text: str, language: str) -> str:
    """ Translate 'Hello world' into es/fr/de/hi """
    print("[DISPATCH] ->translate called")
    supported ={
        "german":"hallo welt",
        "spanish":"hola mundo"
    }
    code = language.strip().lower()
    if code not in [supported]:
        return "Supported language es, fr"
    if text.strip().lower() != 'hello world':
        return "Supported only Hello world"
    return supported[code]

REGISTERD_TOOLS =[add_numbers,translate]

assistant = Agent(
    name="SmargAgent",
    instructions=(
        "You are a helpful assistant" \
        "Use registerd tools when appropriate" \
        "or answer directly if no toll fits"
    ),
    tools=REGISTERD_TOOLS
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


