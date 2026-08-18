def calculate(expression:str):
    """ Simple calculator Tool"""
    try:
        result = eval(expression, {"__builtins__":{}})
        return f"The result of {expression} is {result}"
    except Exception as e:
        return f"Error"

def remember_fact(memory, context, fact: str):
    """ Store fact in both memory and context """
    memory.add("user", f"remember:{fact}")
    context.add("fact",fact)
    return f"Got it. I'll remember that you said : {fact}"

def recall_fact(context):
    """Recall stored fact from context """
    fact = context.get("fact")
    if fact:
        return f"You previously mentioned :{fact}"
    return "I don't have any stored fact yet"

