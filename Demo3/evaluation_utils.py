import os
import re
from rich.console import Console
console = Console()

def clean_text(text : str) -> str:
    """ Lowercase and  remove punctuation for accurate token comparision """
    text = re.sub(r"[\w\s]", "", text.lower())
    return set(text.split())

def evaluate_accuracy(excepted : str , actual : str) -> float:
    """ Improved accurancy check and puntuation cleanup """
    if not excepted:
        console.print("[dim]No expected anser provided, skipping evaluation [/dim]")
        return 0.0
    expected_tokens = clean_text(excepted)
    acutal_tokens =clean_text(actual)

    if not expected_tokens:
        return 0.0
    score =len(expected_tokens & acutal_tokens) /len(expected_tokens)

    console.print(f"[bold blue] Accuracy score [bold blue] {score:.2f}")

    return score

def sugest_improvement(response : str):
    """ Suggest improvement based on the respoonse  length"""
    words = response.split()

    if len(words) <8 :
        console.print("[yello] Add more details or exampls [/yellow]")
    elif len(words) >60:
        console.print("[yello] Try sumarize for clarity [/yellow]")