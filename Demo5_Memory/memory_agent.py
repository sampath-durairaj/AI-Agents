import os
import sys
import json
from dotenv import load_dotenv
from openai import OpenAI
from sessionmemorydemo import SessionMemory

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_INSTRUCTION = (
    "You are a helpful assistant, Use  recent conversation context if provided. Be concise and precise"
)

STATE_PATH ="session_state.json"

def load_memory() ->SessionMemory:
    """ Load saved memory from file if available """
    mem = SessionMemory(max_turns=5, enable_summarize=True)
    if os.path.exists(STATE_PATH):
        try:
            with open (STATE_PATH, "r", encoding="utf=8") as f:
                mem.load_state(join.load(f))
        except Exception:
            pass
    return mem

def chat_once(user_input : str, memry : SessionMemory , model: str ="gpt-4.1-mini") -> str:
    """ send one message to the model with session memory context. Ensures a single, clean reply is returned and stored"
    """
    memry.add_user(user_input)

    messages =[{"role": "system", "content": SYSTEM_INSTRUCTION}]
    messages += memry.context_messages()
    messages.append({"role":"user", "content" : user_input})

    resp =client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.3
    )

    if resp.choices and resp.choices[0].message and resp.choices[0].message.content:
        reply = resp.choices[0].message.content.strip()

    memry.add_assistant(reply)

    return reply

    if __name__ == "__main__":

        if len(sys.argv) <2 :
            print("please provide a message e.g ")
            print(" python memory_ageny.py   my name is sharah")
            sys.exit(1)

        if sys.argv[1] =="--reset":
            if os.path.exists(STATE_PATH):
                os.remove(STATE_PATH)
            print("Sesson memory reset")
            sys.exit(1)

        msg = " ".join(sys.argv[1:])
        mem = load_memory()
        reply =chat_once(msg, mem)
        save_memory(mem)
        print("Assistant ", reply)