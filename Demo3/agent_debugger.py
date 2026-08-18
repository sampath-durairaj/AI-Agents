import os
from openai import OpenAI
from dotenv import load_dotenv
from rich.console import Console

load_dotenv()

console = Console()

class AgentDeugger:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.history =[]

    def ask(self, query:str) -> str:
        """ Send a query to the OpenAI model and store response"""
        console.print(f"[bold] User : [/bold] {query}")
        try:
            response = self.client.chat.completions.create(
                model = "gpt-3.5-turbo",
                messages=[{"role":"user", "content" : query}]
            )
            reply = response.choices[0].message.content
        except Exception as e:
            reply = "Error"
        self.history.append({"query" : query, "respose" : reply})
        return reply

    def debug_last(self):
        """ Detect uncertainty, repetation, or short replies """
        if not self.history:
            console.print("[red] No instructions yed to debug [/red]")
            return
        last = self.history[-1]
        console.print("[bold] Debuggng last messages [/bold]")
        print(f"Prompt {last['query']}")
        print(f"Response {last['response']}")

        resp = last["response"].lower()

        if "i think" in resp or "may be" in resp:
            console.print("[red] possible uncertainty detected [/red]")
        if len(resp) < 10:
            console.print("[red] Response seems to be short or incomplete [/red]")
        if last["query"].lower() in resp:
            console.print("[yellow] Possible echo detected [/yellow]")

        

