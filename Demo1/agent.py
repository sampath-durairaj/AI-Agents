import os
from dotenv import load_dotenv
from openai import OpenAI
from memory import SessionMemory
from contextmanager import ContextManager
from fuctions import calculate, remember_fact,recall_fact

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class IntegratedAgent:
    def __init__(self):
        self.memory= SessionMemory()
        self.context = ContextManager()

    def process(self, query :str):
        """ Decide which function or  reasoning path to use"""
        if query.startswith("calculator"):
            expr = query.replace("calculate","").strip()
            result = calculate(expr)
        elif query.startswith("remember"):
            fact = query.replace("remember","").strip()
            result = remember_fact(self.context)
        else:
            prompt = f"context: {self.context.all}\nUser : {query}\n Answer concisely "
            response = client.responses.create(
                model="gpt-3.5-turbo",
                input=prompt
            )
            result = response.output_text

        self.memory.add("assistant",result)
        return result
