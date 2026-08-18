from rich.console import Console
from agent import ScenarioAgent

console = Console()

def run_math_scenario(agent: ScenarioAgent):
    console.rule("[bold cyan] Math Scenario")
    while True:
        try:
            exp = console.input("[bold yellow] Enter a math expression, 'quit' to exit [/bold yellow]").strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[red]Input interrupted, exiting math scenario.[/red]")
            break
        if exp.lower() in ["quit", "exit"]:
            break
        if not exp:
            console.print("[red] Please enter valid expression [/red]")
            continue
        out = agent.main(exp)
        console.print(f"[green] Result : {out} [/green]")

def run_summary_scenario(agent: ScenarioAgent):
    console.rule("[bold cyan] Summary scenario")
    console.print("[bold yellow] Enter a text you want summarized. Submit a blank line to finish [/bold yellow]")
    lines = []
    while True:
        try:
            line = input()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[red]Input interrupted, finishing summary input.[/red]")
            break
        if line.strip() == "":
            break
        lines.append(line)
    text = "\n".join(lines).strip()
    if not text:
        console.print("[red] No text entered [/red]")
        return
    out = agent.summarize(text)
    console.print(f"[green] Summary: {out} [/green]")

def run_planning_scenario(agent: ScenarioAgent):
    console.rule("[bold cyan] Planning Scenario")
    try:
        goal = console.input("[bold yellow] Enter your goal [/bold yellow]").strip()
    except (EOFError, KeyboardInterrupt):
        console.print("\n[red]Input interrupted, aborting planning scenario.[/red]")
        return
    if not goal:
        console.print("[red] Goal not entered [/red]")
        return
    try:
        constraints = console.input("[bold yellow] Enter constraints (optional) [/bold yellow]").strip()
    except (EOFError, KeyboardInterrupt):
        constraints = None
    out = agent.plan(goal, constraints or None)
    console.print(f"[green] Generated plan : [/green]\n{out}\n")

