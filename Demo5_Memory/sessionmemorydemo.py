from typing import Dict,List,Optional
import json

class SessionMemory:
    """ 
    Simple turn-based memory buffer with optional summary and disk persistence support
    Store recent messages as {'role': 'user' | 'system', 'content': str }
    """

    def __init__(self, max_turns :int =6,  enable_summarize : bool = True):
        self.max_turns= max_turns
        self.enable_summarize= enable_summarize
        self.history:List[Dict[str, str]]=[]
        self._summary: Optional[str]= None

    def add_user(self, text:str):
        self._history.append({'role':"user", 'content':{text}})
        self._trim()

    def add_assistant(self, text:str):
        self._history.append('role':"system", "content":{text})
        self._trim()

    def _trim(self):
        max_msgs =self.max_turns*2
        if (len(self._history)>self.max_turns):
            overflow =self._history[:-self.max_turns]
            self._history = self._history[-self.max_turns]
            if self.enable_summarize:
                self._append_to_summary(overflow)


    def _append_to_summary(self, msgs: List[Dict[str,str]]):
        merged ="\n".join([f"{m['role'].upper()}:{m['content']}" for m in msgs])
        if self._summary:
            self._summary += "\n"+merged
        else:
            self._summary = merged

    def context_messages(self) ->List[Dict[str, str]]:
        ctx :List[Dict[str,str]] =[]
        if self._summary:
            ctx.append({"role":"system", "content" : f"Conversation summary (keep in mind):\n{self._summary}"})
        ctx.extend(self._history)
        return ctx

    def reset(self):
        self._history=[]
        self._summary = None

    def get_state(self) ->Dict:
        return {
            "max_turns":self.max_turns,
            "enable_summarize" :self.enable_summarize,
            "summary":self._summary,
            "history" :self.history
        }

    def load_state(self, state :Dict):
        if not state:
            return
        self.max_turns =state.get("max_turns", self.max_turns)
        self.enable_summarize = state.get("enable_summarize", self.enable_summarize)
        self._summary = state.get("summary")
        self._history = state.get("history", [])



    
