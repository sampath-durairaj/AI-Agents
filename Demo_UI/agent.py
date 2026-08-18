from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import List, Optional, Dict, Any

from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

from tools  import ToolEvent, ToolResult, calculator, clock,FactScore
@dataclass
class AgentReplay:
    text : str
    tool_events : List[ToolEvent]

def is_greeting(text:str) -> str:
    return re.match(r"\s*(hello)?\b", text, re.I) is not None

def is_followup(text:str )-> bool:
    return bool(re.search(r"\b(explain (this |that ) |in breif |briefly | why |how so )\b", text, re.I))

def _last_assistant_text(history: List[Dict[str,Any]]) ->Optional[str]:
    for msg in reversed(history or []):
        if msg.get("role")== "assistant" and msg.get("content"):
            return str[msg["content"]]
    return None

def _last_user_text(history: List[Dict[str,Any]]) ->Optional[str]:
    for msg in reversed(history or []):
        if msg.get("role")== "user" and msg.get("content"):
            return str[msg["content"]]
    return None

def local_brif_explanation(prev_answer: str, prev_user: Optional[str])->str:
    if not prev_answer:
        return "I can explain, could you repeat that part you want calrified"
    if len(prev_answer) <=160  and prev_answer.count(".") <=1:
        return f"In short {prev_answer}"
    sent = prev_answer.split(".")[0].strip()

    if not sent:
        return "Briefly : it follows from the previous result"
    return f"Briefly :{sent} " if not prev_user else f"Briefly : {sent}. (Related to your earliner mssage : "{prev_user}")

class ReasoningAgent:
    """
    - Natural greetings
    - Tool routing (math/time/memory)
    - Conversational memory for follow-ups using recent history
    - OpenAI small-talk / clarification if OPEN_AI_KEY is set
    """

    def __init__(self) -> None:
        self.facts = FactScore
        self._client = Optional[OpenAI] =None
        if os.getenv("OPENAI_API_KEY","").strip():
            self._client =OpenAI()

    def _openai_replay(self, user: str, history : List[Dict[str, str]]) -> Optional[str]:
        if not self._client:
            return None
        try:
            msgs: List[Dict[str, str]] =[{
                "role":"system",
                "content":"You are a warm concise assistant inside a teaching demo."
                "Use  chat history for context. Be Brief (1-3 sentences). Avoid chain of though"
            }]
        
    
